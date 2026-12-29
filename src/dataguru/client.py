"""Synchronous DataGuru API client."""
from __future__ import annotations

import os
import random
import re
import time
from pathlib import Path
from typing import IO, Any, Dict, Iterator, List, Mapping, Optional, Union

import httpx

from ._version import __version__
from .errors import DataGuruError, JobFailedError, TimeoutError, error_for

DEFAULT_BASE_URL = "https://api.dataguru.cc"
DEFAULT_TIMEOUT = 120.0  # some scrapes take a while; the API itself caps long calls
CATALOG_TTL = 600.0
MAX_RATE_LIMIT_WAIT = 60.0  # longer Retry-After values are raised as RateLimitError instead of slept on

JOB_ACTIVE = ("SUBMITTED", "QUEUED", "PROCESSING", "RETRYING")
JOB_FAILED = ("FAILED", "EXPIRED", "CANCELLED")

FileInput = Union[str, os.PathLike, bytes, IO[bytes]]


class DataGuru:
    """Client for https://api.dataguru.cc.

    Args:
        api_key: Your DataGuru API key. Defaults to the ``DATAGURU_API_KEY`` environment variable.
            Create one at https://dashboard.dataguru.cc.
        base_url: API host. Defaults to ``DATAGURU_BASE_URL`` or ``https://api.dataguru.cc``.
        timeout: Seconds to wait for each HTTP response.
        max_retries: How many times to retry reads (catalog, job and batch status) on 429, 5xx and
            connection errors. Billed calls (``call``, ``jobs.submit``, ``batches.create``) are only
            retried when nothing ran: the connection failed before sending, or DataGuru's rate limiter
            turned the request away (honouring ``Retry-After``), and when a slow scrape is still running (the
            retry collects its result). You are never charged twice.

    Example::

        from dataguru import DataGuru

        dg = DataGuru()  # reads DATAGURU_API_KEY
        product = dg.call("amazon-products-search", product_url="https://www.amazon.com/dp/B0CHWRXH8B")
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = 2,
        http_client: Optional[httpx.Client] = None,
    ) -> None:
        self.api_key = api_key or os.environ.get("DATAGURU_API_KEY")
        self.base_url = (base_url or os.environ.get("DATAGURU_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")
        self.max_retries = max(0, int(max_retries))
        self._own_http = http_client is None
        self._http = http_client or httpx.Client(timeout=httpx.Timeout(timeout, connect=15.0))
        self._catalog: Optional[tuple] = None  # (fetched_at, {slug: api}, {path: api})

        self.apis = Apis(self)
        self.jobs = Jobs(self)
        self.batches = Batches(self)

    # -- lifecycle ---------------------------------------------------------------------------
    def close(self) -> None:
        if self._own_http:
            self._http.close()

    def __enter__(self) -> "DataGuru":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    def __repr__(self) -> str:
        return f"DataGuru(base_url={self.base_url!r})"

    # -- main entry point --------------------------------------------------------------------
    def call(self, api: str, params: Optional[Mapping[str, Any]] = None, /, **kwargs: Any) -> Any:
        """Runs an API and returns its JSON.

        Args:
            api: The API's slug (``"amazon-products-search"``) or endpoint path (``"amazon/products/search"``).
                Find both at https://dataguru.cc/apis or with ``dg.apis.search(...)``.
            params: Parameters as a dict. Keyword arguments are merged on top, so
                ``dg.call("x", query="shoes")`` and ``dg.call("x", {"query": "shoes"})`` are the same.
                File parameters accept a path, ``bytes`` or an open binary file.

        Billed to your balance at the API's listed price (see ``dg.apis.get(slug)["pricing"]``).
        """
        spec = self.apis._resolve(api)
        values = {**(params or {}), **kwargs}
        declared = {p["name"]: p for p in spec.get("parameters") or []}

        unknown = sorted(set(values) - set(declared))
        if unknown and declared:
            raise DataGuruError(
                f"Unknown parameter(s) {unknown} for '{spec['slug']}'. Valid: {sorted(declared)}."
            )
        missing = sorted(
            n for n, p in declared.items()
            if p.get("required") and values.get(n) in (None, "") and p.get("default_value") in (None, "")
        )
        if missing:
            raise DataGuruError(f"Missing required parameter(s) {missing} for '{spec['slug']}'.")

        method = (spec.get("http_method") or "POST").upper()
        path = spec["endpoint_path"].lstrip("/")
        query: Dict[str, Any] = {}
        body: Dict[str, Any] = {}
        headers: Dict[str, str] = {}
        files: Dict[str, Any] = {}
        for name, value in values.items():
            if value is None:
                continue
            p = declared.get(name, {})
            loc = (p.get("location") or ("QUERY" if method == "GET" else "BODY")).upper()
            if "file" in (p.get("data_type") or "").lower():
                files[name] = _file_tuple(value, name)
            elif loc == "PATH" or f"{{{name}}}" in path:
                path = path.replace(f"{{{name}}}", str(value)).replace(f":{name}", str(value))
            elif loc == "HEADER":
                headers[name] = str(value)
            elif loc == "QUERY" or method == "GET":
                query[name] = _query_value(value)
            else:
                body[name] = value

        kw: Dict[str, Any] = {"params": query or None, "headers": headers or None}
        if files:
            kw["files"] = files
            kw["data"] = {k: _form_value(v) for k, v in body.items()}
        elif method != "GET":
            kw["json"] = body
        return self._request(method, f"/api/v1/{path}", billed=True, **kw)

    # -- HTTP plumbing -----------------------------------------------------------------------
    def _headers(self, extra: Optional[Mapping[str, str]], auth: bool) -> Dict[str, str]:
        h = {"Accept": "application/json", "User-Agent": f"dataguru-python/{__version__}"}
        if auth:
            if not self.api_key:
                raise DataGuruError(
                    "No API key. Pass DataGuru(api_key=...) or set DATAGURU_API_KEY. "
                    "Create a key at https://dashboard.dataguru.cc."
                )
            h["Authorization"] = f"Api-Key {self.api_key}"
        if extra:
            h.update(extra)
        return h

    def _send(
        self,
        method: str,
        path: str,
        *,
        billed: bool = False,
        auth: bool = True,
        headers: Optional[Mapping[str, str]] = None,
        stream: bool = False,
        **kwargs: Any,
    ) -> httpx.Response:
        url = path if path.startswith("http") else f"{self.base_url}{path}"
        req_headers = self._headers(headers, auth)
        attempt = 0
        while True:
            try:
                request = self._http.build_request(method, url, headers=req_headers, **kwargs)
                response = self._http.send(request, stream=stream)
            except (httpx.ConnectError, httpx.ConnectTimeout) as exc:
                # Nothing reached the server, so even a billed call is safe to retry.
                if attempt < self.max_retries:
                    attempt += 1
                    time.sleep(_backoff(attempt))
                    continue
                raise DataGuruError(f"Could not connect to {self.base_url}: {exc}") from exc
            except httpx.TimeoutException as exc:
                raise DataGuruError(
                    f"{method} {path} timed out. Raise DataGuru(timeout=...) or use dg.jobs.submit() for slow APIs."
                ) from exc
            except httpx.HTTPError as exc:
                raise DataGuruError(f"{method} {path} failed: {exc}") from exc

            if attempt < self.max_retries:
                wait = None
                if not billed and response.status_code in (429, 502, 503, 504):
                    wait = min(_retry_after(response) or _backoff(attempt + 1), 30.0)
                elif billed and _still_processing(response, stream):
                    # The scrape is slow and carries on: the same request again collects it, and is charged then.
                    wait = _retry_after(response)
                elif billed and _rejected_by_rate_limiter(response, stream):
                    # DataGuru's own rate limiter answers before anything runs, so nothing was charged.
                    # A 429 relayed from the target site (PROVIDER_RATE_LIMITED) may be billed: not retried.
                    wait = _retry_after(response)
                if wait is not None and wait <= MAX_RATE_LIMIT_WAIT:
                    response.close()
                    attempt += 1
                    time.sleep(wait)
                    continue

            if response.status_code >= 400:
                if stream:
                    response.read()
                raise _error(response)
            return response

    def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = self._send(method, path, **kwargs)
        if response.status_code == 204 or not response.content:
            return None
        try:
            data = response.json()
        except ValueError:
            return response.text
        if isinstance(data, dict) and data.get("success") is False:
            raise _error(response, data)
        return data


class Apis:
    """The public API catalog (no key needed)."""

    def __init__(self, client: DataGuru) -> None:
        self._c = client

    def list(self, *, category: Optional[str] = None, refresh: bool = False) -> List[dict]:
        """Every live API with its slug, endpoint path, method, parameters, pricing and limits."""
        apis = list(self._index(refresh)[1].values())
        if category:
            apis = [a for a in apis if (a.get("category") or "").lower() == category.lower()]
        return apis

    def search(self, query: str, *, limit: int = 10) -> List[dict]:
        """Simple keyword search over API names, slugs, vendors, categories and descriptions."""
        words = [w for w in re.split(r"\W+", query.lower()) if w]
        scored = []
        for a in self.list():
            name = f"{a.get('name', '')} {a.get('slug', '')} {a.get('vendor_name', '')}".lower()
            rest = f"{a.get('category', '')} {a.get('description', '')}".lower()
            score = sum(3 * (w in name) + (w in rest) for w in words)
            if score and all(w in name or w in rest for w in words):
                scored.append((score, -int(a.get("display_order") or 0), a))
        scored.sort(key=lambda t: (t[0], t[1]), reverse=True)
        return [a for *_, a in scored[:limit]]

    def get(self, api: str) -> dict:
        """Full details for one API (slug or endpoint path): parameters, pricing, limits and an example response."""
        spec = self._resolve(api)
        page = self._c._request("GET", f"/api/v1/product-pages/{spec['slug']}/", auth=False)
        details = dict(spec)
        data = (page or {}).get("data") or {}
        for key in ("endpoint_url", "sample_response", "response_fields", "free_balance", "docs_slug"):
            if data.get(key) is not None:
                details[key] = data[key]
        details["docs_url"] = f"https://dataguru.cc/documentation/{data.get('docs_slug') or spec['slug']}/"
        return details

    def _index(self, refresh: bool = False) -> tuple:
        cached = self._c._catalog
        if cached and not refresh and time.monotonic() - cached[0] < CATALOG_TTL:
            return cached
        body = self._c._request("GET", "/api/v1/marketplace/", auth=False)
        apis = [a for a in (body or {}).get("apis") or [] if (a.get("status") or "active").lower() == "active"]
        by_slug = {a["slug"]: a for a in apis}
        by_path = {a["endpoint_path"].strip("/"): a for a in apis}
        self._c._catalog = (time.monotonic(), by_slug, by_path)
        return self._c._catalog

    def _resolve(self, api: str) -> dict:
        key = (api or "").strip()
        if key.startswith(("http://", "https://")):
            key = re.sub(r"^https?://[^/]+/api/v1/", "", key)
        key = key.strip("/")
        if key.startswith("api/v1/"):
            key = key[len("api/v1/"):]
        for refresh in (False, True):  # a new API may have launched since the catalog was cached
            _, by_slug, by_path = self._index(refresh)
            spec = by_slug.get(key) or by_path.get(key)
            if spec:
                return spec
        raise DataGuruError(f"No DataGuru API '{api}'. Browse https://dataguru.cc/apis or use dg.apis.search().")


class Jobs:
    """Async jobs: submit now, collect the result later. Funds are held on submit and only charged on success."""

    def __init__(self, client: DataGuru) -> None:
        self._c = client

    def submit(self, api: str, params: Optional[Mapping[str, Any]] = None, /, **kwargs: Any) -> dict:
        """Queues a call and returns ``{"job_id", "status", "reserved_amount", ...}`` immediately."""
        spec = self._c.apis._resolve(api)
        payload = {"endpoint_path": spec["endpoint_path"], "parameters": {**(params or {}), **kwargs}}
        return self._c._request("POST", "/api/v1/jobs/submit/", json=payload, billed=True)

    def get(self, job_id: str) -> dict:
        """Current job state. Completed jobs include ``data`` and ``telemetry``; failed ones an ``error``."""
        return self._c._request("GET", f"/api/v1/jobs/{job_id}/")

    def wait(self, job_id: str, *, timeout: Optional[float] = 600.0, poll_interval: float = 2.0) -> Any:
        """Polls until the job finishes and returns its ``data``. Raises JobFailedError or TimeoutError."""
        deadline = None if timeout is None else time.monotonic() + timeout
        interval = poll_interval
        while True:
            job = self._get_any(job_id)
            status = job.get("status")
            if status == "COMPLETED":
                return job.get("data")
            if status in JOB_FAILED:
                raise JobFailedError(job)
            if deadline is not None and time.monotonic() + interval > deadline:
                raise TimeoutError(f"Job {job_id} still {status} after {timeout:g}s; it keeps running — check later.")
            time.sleep(interval)
            interval = min(interval * 1.5, 15.0)

    def run(self, api: str, params: Optional[Mapping[str, Any]] = None, /, *, timeout: Optional[float] = 600.0,
            **kwargs: Any) -> Any:
        """``submit`` + ``wait`` in one go."""
        job = self.submit(api, params, **kwargs)
        return self.wait(job["job_id"], timeout=timeout)

    def _get_any(self, job_id: str) -> dict:
        # Failed jobs come back as HTTP 200 with success=false; read them without raising.
        response = self._c._send("GET", f"/api/v1/jobs/{job_id}/")
        return response.json()


class Batches:
    """Batch processing: upload a CSV (one request per row), follow progress, download results."""

    def __init__(self, client: DataGuru) -> None:
        self._c = client

    def create(self, api: str, file: FileInput, *, file_name: Optional[str] = None) -> dict:
        """Uploads a CSV whose columns are the API's parameter names. Returns the batch with its ``batch_id``.

        Funds are held a chunk of rows at a time; if the balance runs out the batch pauses
        (status ``WAITING_FOR_FUNDS``) and resumes after a top-up.
        """
        spec = self._c.apis._resolve(api)
        name, content, ctype = _file_tuple(file, "batch.csv")
        if file_name:
            name = file_name
        return self._c._request(
            "POST", "/api/v1/batches/",
            data={"endpoint_path": spec["endpoint_path"]},
            files={"file": (name, content, ctype if ctype != "application/octet-stream" else "text/csv")},
            billed=True,
        )

    def get(self, batch_id: str) -> dict:
        """Status, row counts (``rows``), ``progress`` (0-1) and ``billing`` of a batch."""
        return self._c._request("GET", f"/api/v1/batches/{batch_id}/")

    def list(self, *, status: Optional[str] = None, page: int = 1, page_size: int = 20) -> dict:
        """Your batches, newest first. ``status`` may be ACTIVE, PROCESSING, WAITING_FOR_FUNDS, COMPLETED, CANCELLED or EXPIRED."""
        params = {"page": page, "page_size": page_size}
        if status:
            params["status"] = status.upper()
        return self._c._request("GET", "/api/v1/batches/", params=params)

    def cancel(self, batch_id: str) -> dict:
        """Stops a batch. Rows not yet started are cancelled and refunded; running rows finish."""
        return self._c._request("POST", f"/api/v1/batches/{batch_id}/cancel/")

    def rows(self, batch_id: str, *, status: Optional[str] = None, page: int = 1, page_size: int = 100) -> dict:
        """Per-row status without result payloads. ``status``: succeeded, failed or pending."""
        params: Dict[str, Any] = {"page": page, "page_size": page_size}
        if status:
            params["status"] = status.lower()
        return self._c._request("GET", f"/api/v1/batches/{batch_id}/rows/", params=params)

    def wait(self, batch_id: str, *, timeout: Optional[float] = None, poll_interval: float = 10.0) -> dict:
        """Polls until the batch finishes (completed, cancelled or expired) and returns its final state."""
        deadline = None if timeout is None else time.monotonic() + timeout
        while True:
            batch = self.get(batch_id)
            if batch.get("finished"):
                return batch
            if deadline is not None and time.monotonic() + poll_interval > deadline:
                raise TimeoutError(
                    f"Batch {batch_id} is {batch.get('status')} at {batch.get('progress', 0):.0%} after {timeout:g}s; "
                    "it keeps running — check later."
                )
            time.sleep(poll_interval)

    def results(self, batch_id: str) -> List[dict]:
        """All rows as a list of ``{input, status, data | error, ...}``. Pending rows show status PENDING."""
        return self._c._request("GET", f"/api/v1/batches/{batch_id}/results.json")

    def iter_results(self, batch_id: str) -> Iterator[dict]:
        """Streams rows one at a time (JSON Lines) — use this for very large batches."""
        import json

        response = self._c._send("GET", f"/api/v1/batches/{batch_id}/results.jsonl", stream=True)
        try:
            for line in response.iter_lines():
                if line.strip():
                    yield json.loads(line)
        finally:
            response.close()

    def download(self, batch_id: str, path: Union[str, os.PathLike], *, format: Optional[str] = None) -> Path:
        """Saves results to ``path``. ``format`` is json, jsonl or csv (the CSV is a per-row summary
        without the data payloads); by default it is taken from the file extension."""
        dest = Path(path)
        fmt = (format or dest.suffix.lstrip(".") or "json").lower()
        if fmt not in ("json", "jsonl", "csv"):
            raise DataGuruError("format must be 'json', 'jsonl' or 'csv'.")
        response = self._c._send("GET", f"/api/v1/batches/{batch_id}/results.{fmt}", stream=True)
        try:
            with dest.open("wb") as fh:
                for chunk in response.iter_bytes():
                    fh.write(chunk)
        finally:
            response.close()
        return dest


# -- helpers ---------------------------------------------------------------------------------
def _file_tuple(value: FileInput, default_name: str) -> tuple:
    if isinstance(value, (str, os.PathLike)):
        p = Path(value)
        return (p.name, p.read_bytes(), _guess_type(p.name))
    if isinstance(value, (bytes, bytearray)):
        return (default_name, bytes(value), _guess_type(default_name))
    if hasattr(value, "read"):
        name = os.path.basename(getattr(value, "name", "") or "") or default_name
        return (name, value.read(), _guess_type(name))
    if isinstance(value, tuple):
        return value
    raise DataGuruError(f"Unsupported file value for '{default_name}': {type(value).__name__}")


def _guess_type(name: str) -> str:
    import mimetypes

    return mimetypes.guess_type(name)[0] or "application/octet-stream"


def _query_value(value: Any) -> Any:
    if isinstance(value, bool):
        return "true" if value else "false"
    return value


def _form_value(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (dict, list)):
        import json

        return json.dumps(value)
    return str(value)


def _retry_after(response: httpx.Response) -> Optional[float]:
    raw = response.headers.get("Retry-After")
    try:
        return max(0.0, float(raw)) if raw else None
    except ValueError:
        return None


def _rejected_by_rate_limiter(response: httpx.Response, stream: bool) -> bool:
    return _uncharged_retry(response, stream, 429, "RATE_LIMIT_EXCEEDED")


def _still_processing(response: httpx.Response, stream: bool) -> bool:
    return _uncharged_retry(response, stream, 503, "STILL_PROCESSING")


def _uncharged_retry(response: httpx.Response, stream: bool, status: int, code: str) -> bool:
    if response.status_code != status or _retry_after(response) is None:
        return False
    if stream:
        response.read()
    try:
        err = response.json().get("error")
    except (ValueError, AttributeError):
        return False
    return isinstance(err, dict) and err.get("code") == code


def _backoff(attempt: int) -> float:
    return min(0.5 * 2 ** (attempt - 1), 8.0) + random.uniform(0, 0.25)


def _error(response: httpx.Response, body: Any = None) -> Exception:
    if body is None:
        try:
            body = response.json()
        except ValueError:
            body = response.text
    return error_for(response.status_code, body, response.headers.get("X-Request-ID"), _retry_after(response))
