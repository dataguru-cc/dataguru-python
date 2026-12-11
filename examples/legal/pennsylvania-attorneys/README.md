# Pennsylvania Attorneys API: Python example

Search every attorney registered in Pennsylvania by attorney ID, name, employer, city, county, ZIP or status. Returns admission date, registration status, employer, address, phone, disciplinary district and whether public discipline exists. Refreshed weekly from the Disciplinary Board's attorney register.

A working Python example for the DataGuru **Pennsylvania Attorneys API**, a Pennsylvania Attorneys scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pennsylvania-attorneys/
- Documentation: https://dataguru.cc/documentation/pennsylvania-attorneys/
- Endpoint: `GET https://api.dataguru.cc/api/v1/pennsylvania/attorneys`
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
| `admission_year` | integer | no | Year admitted in Pennsylvania, e.g. 2015. |
| `bar_number` | string | no | Pennsylvania attorney ID, e.g. 77706. |
| `city` | string | no | City of the address on file, e.g. Philadelphia. |
| `county` | string | no | County of the address on file, e.g. Allegheny. |
| `firm` | string | no | Part of the employer or firm name, e.g. Dechert. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `q` | string | no | Free-text search across name, employer, city and county. |
| `state` | string | no | Two-letter state of the address on file, e.g. PA or NJ. |
| `status` | string | no | Registration status, e.g. Active, Inactive, Retired, Administrative Suspension. |
| `zip` | string | no | ZIP code or its beginning, e.g. 191. |

## Response


The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "...": "Fields returned by the data source",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Pennsylvania Attorneys",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl "https://api.dataguru.cc/api/v1/pennsylvania/attorneys?city=Philadelphia&page_size=5" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY"
```

## Related APIs

- [California Attorneys](../../legal/california-attorneys/) (https://dataguru.cc/apis/california-attorneys/)
- [New York Attorneys](../../legal/new-york-attorneys/) (https://dataguru.cc/apis/new-york-attorneys/)
- [Florida Attorneys](../../legal/florida-attorneys/) (https://dataguru.cc/apis/florida-attorneys/)
- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [PDF to JSON](../../document-processing/pdf-parser/) (https://dataguru.cc/apis/pdf-parser/)
