# Texas Attorneys API: Python example

Search every member of the State Bar of Texas by bar card number, name, firm, city, ZIP, practice area, law school or status. Returns license date and status, firm, address, phone, website, practice areas, courts of admittance, law school and public discipline. Refreshed weekly from the Bar's public directory.

A working Python example for the DataGuru **Texas Attorneys API**, a State Bar of Texas scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/texas-attorneys/
- Documentation: https://dataguru.cc/documentation/texas-attorneys/
- Endpoint: `GET https://api.dataguru.cc/api/v1/texas/attorneys`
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
| `admission_year` | integer | no | Year first licensed in Texas, e.g. 2015. |
| `bar_number` | string | no | Texas bar card number, e.g. 24138951. |
| `city` | string | no | City of the address on file, e.g. Houston. |
| `firm` | string | no | Part of the firm or organisation name, e.g. Greenberg. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `law_school` | string | no | Part of the law school name, e.g. Baylor. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `practice_area` | string | no | Practice area, e.g. Family, Criminal or Intellectual Property. |
| `q` | string | no | Free-text search across name, firm, city, law school and practice areas. |
| `state` | string | no | Two-letter state of the address on file, e.g. TX. |
| `status` | string | no | License status, e.g. Eligible to Practice in Texas, Inactive, Deceased. |
| `zip` | string | no | ZIP code or its beginning, e.g. 770. |

## Response


The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "...": "Fields returned by the data source",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Texas Attorneys",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl "https://api.dataguru.cc/api/v1/texas/attorneys?city=Houston&page_size=5" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY"
```

## Related APIs

- [California Attorneys](../../legal/california-attorneys/) (https://dataguru.cc/apis/california-attorneys/)
- [New York Attorneys](../../legal/new-york-attorneys/) (https://dataguru.cc/apis/new-york-attorneys/)
- [Florida Attorneys](../../legal/florida-attorneys/) (https://dataguru.cc/apis/florida-attorneys/)
- [Pennsylvania Attorneys](../../legal/pennsylvania-attorneys/) (https://dataguru.cc/apis/pennsylvania-attorneys/)
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
