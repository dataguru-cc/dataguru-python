import json

import httpx
import pytest
import respx

from dataguru import (
    AuthenticationError,
    DataGuru,
    DataGuruError,
    InsufficientBalanceError,
    JobFailedError,
    RateLimitError,
    ValidationError,
)

BASE = "https://api.dataguru.cc"
CATALOG = {
    "count": 3,
    "apis": [
        {
            "slug": "amazon-products-search", "name": "Amazon Product Search", "category": "E-Commerce",
            "description": "Search for products on Amazon.", "endpoint_path": "amazon/products/search",
            "http_method": "POST", "status": "active", "vendor_name": "Amazon", "display_order": 1,
            "parameters": [{"name": "product_url", "data_type": "string", "location": "BODY", "required": True}],
            "pricing": {"customer_price": 0.0012},
        },
        {
            "slug": "inspiring-quotes", "name": "Inspiring Quotes", "category": "Utility",
            "description": "Random quotes.", "endpoint_path": "quotes/random", "http_method": "GET",
            "status": "active", "vendor_name": "Zen Quotes", "display_order": 5,
            "parameters": [{"name": "limit", "data_type": "integer", "location": "QUERY", "required": False}],
        },
        {
            "slug": "pdf-parser", "name": "PDF Parser", "category": "Documents", "description": "Parse PDFs.",
            "endpoint_path": "documents/pdf/parse", "http_method": "POST", "status": "active",
            "parameters": [
                {"name": "file", "data_type": "file", "location": "BODY", "required": True},
                {"name": "pages", "data_type": "string", "location": "BODY", "required": False},
            ],
        },
    ],
}


@pytest.fixture
def dg():
    with respx.mock(base_url=BASE, assert_all_called=False) as mock:
        mock.get("/api/v1/marketplace/").respond(json=CATALOG)
        client = DataGuru(api_key="pk.secret", max_retries=2)
        client._mock = mock
        yield client
        client.close()


def test_call_post_by_slug_sends_json_and_key(dg):
    route = dg._mock.post("/api/v1/amazon/products/search").respond(json={"title": "Echo"})
    assert dg.call("amazon-products-search", product_url="https://amazon.com/dp/B000000000") == {"title": "Echo"}
    req = route.calls.last.request
    assert req.headers["Authorization"] == "Api-Key pk.secret"
    assert json.loads(req.content) == {"product_url": "https://amazon.com/dp/B000000000"}


def test_call_get_by_path_uses_query(dg):
    route = dg._mock.get("/api/v1/quotes/random").respond(json=[{"q": "hi"}])
    assert dg.call("/quotes/random", {"limit": 2}) == [{"q": "hi"}]
    assert route.calls.last.request.url.params["limit"] == "2"


def test_call_file_param_is_multipart(dg):
    route = dg._mock.post("/api/v1/documents/pdf/parse").respond(json={"text": "x"})
    dg.call("pdf-parser", file=b"%PDF-1.4", pages="1-2")
    req = route.calls.last.request
    assert req.headers["Content-Type"].startswith("multipart/form-data")
    assert b"%PDF-1.4" in req.content and b"1-2" in req.content


def test_unknown_and_missing_params_fail_locally(dg):
    with pytest.raises(DataGuruError, match="Unknown"):
        dg.call("amazon-products-search", product_url="u", bogus=1)
    with pytest.raises(DataGuruError, match="Missing"):
        dg.call("amazon-products-search")
    with pytest.raises(DataGuruError, match="No DataGuru API"):
        dg.call("nope")


def test_error_mapping(dg):
    dg._mock.post("/api/v1/amazon/products/search").mock(side_effect=[
        httpx.Response(402, json={"success": False, "error": "Insufficient balance", "code": "INSUFFICIENT_BALANCE"}),
        httpx.Response(400, json={"success": False, "error": "Validation error", "details": {"product_url": ["bad"]}}),
        httpx.Response(401, json={"detail": "Authentication credentials were not provided."}),
        httpx.Response(429, json={"success": False, "error": {"code": "RATE_LIMITED", "message": "slow down"}},
                       headers={"Retry-After": "7", "X-Request-ID": "req-1"}),
    ])
    with pytest.raises(InsufficientBalanceError) as e:
        dg.call("amazon-products-search", product_url="u")
    assert e.value.code == "INSUFFICIENT_BALANCE"
    with pytest.raises(ValidationError) as e:
        dg.call("amazon-products-search", product_url="u")
    assert e.value.details == {"product_url": ["bad"]}
    with pytest.raises(AuthenticationError, match="credentials"):
        dg.call("amazon-products-search", product_url="u")
    with pytest.raises(RateLimitError) as e:  # code isn't RATE_LIMIT_EXCEEDED: not retried
        dg.call("amazon-products-search", product_url="u")
    assert e.value.retry_after == 7 and e.value.request_id == "req-1" and e.value.code == "RATE_LIMITED"


def test_reads_retry_but_billed_calls_do_not(dg, monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    job = dg._mock.get("/api/v1/jobs/j1/").mock(side_effect=[
        httpx.Response(503), httpx.Response(200, json={"success": True, "status": "PROCESSING"}),
    ])
    assert dg.jobs.get("j1")["status"] == "PROCESSING" and job.call_count == 2
    call = dg._mock.post("/api/v1/amazon/products/search").respond(503, json={"success": False, "error": "down"})
    with pytest.raises(DataGuruError):
        dg.call("amazon-products-search", product_url="u")
    assert call.call_count == 1


def test_missing_key_is_clear(monkeypatch):
    monkeypatch.delenv("DATAGURU_API_KEY", raising=False)
    with respx.mock(base_url=BASE) as mock:
        mock.get("/api/v1/marketplace/").respond(json=CATALOG)
        with pytest.raises(DataGuruError, match="No API key"):
            DataGuru().call("inspiring-quotes")


def test_search_and_list(dg):
    assert [a["slug"] for a in dg.apis.search("amazon")] == ["amazon-products-search"]
    assert [a["slug"] for a in dg.apis.list(category="utility")] == ["inspiring-quotes"]


def test_jobs_submit_and_wait(dg, monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    sub = dg._mock.post("/api/v1/jobs/submit/").respond(202, json={"success": True, "job_id": "j2", "status": "SUBMITTED"})
    dg._mock.get("/api/v1/jobs/j2/").mock(side_effect=[
        httpx.Response(200, json={"success": True, "status": "QUEUED"}),
        httpx.Response(200, json={"success": True, "status": "COMPLETED", "data": {"ok": 1}}),
    ])
    assert dg.jobs.run("amazon-products-search", product_url="u") == {"ok": 1}
    assert json.loads(sub.calls.last.request.content) == {
        "endpoint_path": "amazon/products/search", "parameters": {"product_url": "u"},
    }


def test_job_failure(dg):
    dg._mock.get("/api/v1/jobs/j3/").respond(json={
        "success": False, "job_id": "j3", "status": "FAILED", "error": {"code": "NOT_FOUND", "message": "gone"},
    })
    with pytest.raises(JobFailedError) as e:
        dg.jobs.wait("j3")
    assert e.value.code == "NOT_FOUND"


def test_batches(dg, tmp_path, monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    csv = tmp_path / "rows.csv"
    csv.write_text("product_url\nhttps://amazon.com/dp/B000000000\n")
    create = dg._mock.post("/api/v1/batches/").respond(202, json={"success": True, "batch_id": "b1", "finished": False})
    dg._mock.get("/api/v1/batches/b1/").mock(side_effect=[
        httpx.Response(200, json={"success": True, "finished": False, "status": "PROCESSING", "progress": 0.5}),
        httpx.Response(200, json={"success": True, "finished": True, "status": "COMPLETED", "progress": 1.0}),
    ])
    dg._mock.get("/api/v1/batches/b1/results.jsonl").respond(text='{"status": "SUCCEEDED"}\n{"status": "FAILED"}\n')
    dg._mock.get("/api/v1/batches/b1/results.csv").respond(text="product_url,status\n")

    assert dg.batches.create("amazon-products-search", csv)["batch_id"] == "b1"
    body = create.calls.last.request.content
    assert b'name="endpoint_path"' in body and b"amazon/products/search" in body and b'filename="rows.csv"' in body
    assert dg.batches.wait("b1")["status"] == "COMPLETED"
    assert [r["status"] for r in dg.batches.iter_results("b1")] == ["SUCCEEDED", "FAILED"]
    out = dg.batches.download("b1", tmp_path / "out.csv")
    assert out.read_text() == "product_url,status\n"


def test_billed_call_retries_only_dataguru_rate_limit(dg, monkeypatch):
    slept = []
    monkeypatch.setattr("time.sleep", slept.append)
    own = {"success": False, "error": {"code": "RATE_LIMIT_EXCEEDED", "message": "slow down"}}
    upstream = {"success": False, "error": {"code": "PROVIDER_RATE_LIMITED", "message": "site busy"}}
    route = dg._mock.post("/api/v1/amazon/products/search").mock(side_effect=[
        httpx.Response(429, json=own, headers={"Retry-After": "3"}),
        httpx.Response(200, json={"title": "ok"}),
        httpx.Response(429, json=upstream, headers={"Retry-After": "3"}),
        httpx.Response(429, json=own, headers={"Retry-After": "600"}),
    ])
    assert dg.call("amazon-products-search", product_url="u") == {"title": "ok"}
    assert slept == [3.0] and route.call_count == 2
    with pytest.raises(RateLimitError):  # relayed from the target site: may be billed, so no retry
        dg.call("amazon-products-search", product_url="u")
    with pytest.raises(RateLimitError):  # wait too long to sleep on
        dg.call("amazon-products-search", product_url="u")
    assert route.call_count == 4


def test_billed_call_collects_a_slow_result(dg, monkeypatch):
    slept = []
    monkeypatch.setattr("time.sleep", slept.append)
    running = {"success": False, "error": {"code": "STILL_PROCESSING", "message": "Still working on this request."}}
    other = {"success": False, "error": {"code": "PROVIDER_UNAVAILABLE", "message": "maintenance"}}
    route = dg._mock.post("/api/v1/amazon/products/search").mock(side_effect=[
        httpx.Response(503, json=running, headers={"Retry-After": "15"}),
        httpx.Response(503, json=running, headers={"Retry-After": "15"}),
        httpx.Response(200, json={"title": "ok"}),
        httpx.Response(503, json=other, headers={"Retry-After": "15"}),
    ])
    assert dg.call("amazon-products-search", product_url="u") == {"title": "ok"}
    assert slept == [15.0, 15.0] and route.call_count == 3
    with pytest.raises(DataGuruError):  # any other 503 isn't retried
        dg.call("amazon-products-search", product_url="u")
    assert route.call_count == 4
