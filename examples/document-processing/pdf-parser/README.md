# PDF to JSON API: Python example

Upload a PDF and get back structured JSON/CSV. Async: submit a job, then poll for the result.

A working Python example for the DataGuru **PDF to JSON API**.

- API page: https://dataguru.cc/apis/pdf-parser/
- Documentation: https://dataguru.cc/documentation/pdf-parser/
- Endpoint: `POST https://api.dataguru.cc/api/v1/documents/pdf-parser/jobs`
- Price: $0.02 per request ($20.00 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py document.pdf
```

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `file` | file | yes | The PDF file to extract. |
| `key_fields` | string | no | Comma-separated list of fields to extract. |

## Response


The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "...": "Fields returned by the data source",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PDF to JSON",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/documents/pdf-parser/jobs" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -F "file=@document.pdf"
```

## Related APIs

- [Bulk Resume Parser](../../document-processing/resume-parser/) (https://dataguru.cc/apis/resume-parser/)
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Google Search](../../search-engine/google-search/) (https://dataguru.cc/apis/google-search/)
