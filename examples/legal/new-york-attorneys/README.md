# New York Attorneys API: Python example

Search every attorney registered in New York State by registration number, name, firm location, county, law school or registration status. Returns firm, full address, phone, year admitted, judicial department, law school and current registration status. Refreshed weekly from the official NYS Attorney Registration database.

A working Python example for the DataGuru **New York Attorneys API**, a NY Attorneys scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/new-york-attorneys/
- Documentation: https://dataguru.cc/documentation/new-york-attorneys/
- Endpoint: `GET https://api.dataguru.cc/api/v1/new-york/attorneys`
- Price: $0.001 per record returned ($1.00 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `bar_number` | string | no | NYS attorney registration number, e.g. 6399174. |
| `city` | string | no | City of the registered address, e.g. Brooklyn. |
| `county` | string | no | New York county of the registered address, e.g. Kings. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `law_school` | string | no | Part of the law school name, e.g. Columbia. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `q` | string | no | Free-text search across name, firm, city and law school. |
| `state` | string | no | Two-letter state of the registered address, e.g. NY or NJ. |
| `status` | string | no | Registration status, e.g. Currently registered, Delinquent, Retired. |
| `zip` | string | no | ZIP code or its beginning, e.g. 100. |

## Response


The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "...": "Fields returned by the data source",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "New York Attorneys",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl "https://api.dataguru.cc/api/v1/new-york/attorneys?last_name=Smith&city=Brooklyn&page_size=5" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY"
```

## Related APIs

- [California Attorneys](../../legal/california-attorneys/) (https://dataguru.cc/apis/california-attorneys/)
- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [PDF to JSON](../../document-processing/pdf-parser/) (https://dataguru.cc/apis/pdf-parser/)
- [Bulk Resume Parser](../../document-processing/resume-parser/) (https://dataguru.cc/apis/resume-parser/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
