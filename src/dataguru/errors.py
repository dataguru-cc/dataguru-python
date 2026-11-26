"""Exceptions raised by the DataGuru client."""
from __future__ import annotations

from typing import Any, Optional


class DataGuruError(Exception):
    """Base class for every error raised by this package."""


class APIError(DataGuruError):
    """The API answered with an error status (or ``"success": false``).

    Attributes:
        status_code: HTTP status of the response.
        code: DataGuru error code when the API sent one (e.g. ``"INSUFFICIENT_BALANCE"``).
        message: Human-readable error message.
        details: Extra error details, such as per-parameter validation errors.
        request_id: The ``X-Request-ID`` of the call; include it when contacting support.
        body: The decoded response body.
    """

    def __init__(
        self,
        message: str,
        *,
        status_code: int,
        code: Optional[str] = None,
        details: Any = None,
        request_id: Optional[str] = None,
        body: Any = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.code = code
        self.details = details
        self.request_id = request_id
        self.body = body

    def __str__(self) -> str:
        parts = [f"HTTP {self.status_code}"]
        if self.code:
            parts.append(self.code)
        text = f"[{' '.join(parts)}] {self.message}"
        if self.details:
            text += f" — {self.details}"
        if self.request_id:
            text += f" (request_id={self.request_id})"
        return text


class ValidationError(APIError):
    """400: a parameter is missing or invalid. See ``details``."""


class AuthenticationError(APIError):
    """401/403: the API key is missing, invalid, revoked or lacks access."""


class InsufficientBalanceError(APIError):
    """402: the account balance is too low for this request. Top up at https://dashboard.dataguru.cc."""


class NotFoundError(APIError):
    """404: the API, job or batch does not exist (or belongs to another account)."""


class ConflictError(APIError):
    """409: the resource is in a state that does not allow this action (e.g. cancelling a finished batch)."""


class RateLimitError(APIError):
    """429: too many requests. ``retry_after`` holds the server's suggested wait in seconds, if sent."""

    def __init__(self, *args: Any, retry_after: Optional[float] = None, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.retry_after = retry_after


class ServerError(APIError):
    """5xx: DataGuru or the upstream site failed. Usually safe to retry later."""


class JobFailedError(DataGuruError):
    """An async job finished as FAILED, EXPIRED or CANCELLED. Failed jobs are not billed."""

    def __init__(self, job: dict) -> None:
        self.job = job
        self.job_id = job.get("job_id")
        self.status = job.get("status")
        err = job.get("error") or {}
        self.code = err.get("code") if isinstance(err, dict) else None
        msg = err.get("message") if isinstance(err, dict) else str(err or "")
        super().__init__(f"Job {self.job_id} {str(self.status).lower()}: {msg or 'no details'}")


class TimeoutError(DataGuruError):  # noqa: A001 - deliberately scoped to this package
    """Waiting for a job or batch exceeded the given timeout. The job/batch keeps running server-side."""


_BY_STATUS = {
    400: ValidationError,
    401: AuthenticationError,
    403: AuthenticationError,
    402: InsufficientBalanceError,
    404: NotFoundError,
    409: ConflictError,
    429: RateLimitError,
}


def error_for(status_code: int, body: Any, request_id: Optional[str], retry_after: Optional[float]) -> APIError:
    """Builds the right APIError subclass from any of the API's error body shapes."""
    code = message = details = None
    if isinstance(body, dict):
        err = body.get("error")
        if isinstance(err, dict):  # {"error": {"code": ..., "message": ...}}
            code, message, details = err.get("code"), err.get("message"), err.get("details")
        elif isinstance(err, str):
            # {"error": "message", "code": ...} or {"error": "code_slug", "message": "..."}
            if body.get("message"):
                code, message = err, body["message"]
            else:
                message, code = err, body.get("code")
        message = message or body.get("message") or body.get("detail")
        details = details or body.get("details")
        request_id = request_id or body.get("request_id")
        code = code or body.get("code")
    elif isinstance(body, str) and body.strip():
        message = body.strip()[:500]
    message = str(message or f"Request failed with HTTP {status_code}")

    cls = _BY_STATUS.get(status_code) or (ServerError if status_code >= 500 else APIError)
    kwargs = dict(status_code=status_code, code=code, details=details, request_id=request_id, body=body)
    if cls is RateLimitError:
        return RateLimitError(message, retry_after=retry_after, **kwargs)
    return cls(message, **kwargs)
