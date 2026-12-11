# Florida Attorneys API: Python example

Search every member of The Florida Bar by bar number, name, firm, city, ZIP or standing. Returns firm, full address, office, cell and fax numbers, email, membership status and eligibility to practise. Refreshed weekly from the Bar's public member directory.

A working Python example for the DataGuru **Florida Attorneys API**, a FL Attorneys scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/florida-attorneys/
- Documentation: https://dataguru.cc/documentation/florida-attorneys/
- Endpoint: `GET https://api.dataguru.cc/api/v1/florida/attorneys`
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
| `bar_number` | string | no | Florida Bar number, e.g. 864366. |
| `city` | string | no | City of the address on file, e.g. Miami. |
| `firm` | string | no | Part of the firm or organisation name, e.g. Greenberg. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `q` | string | no | Free-text search across name, firm and city. |
| `state` | string | no | Two-letter state of the address on file, e.g. FL or NY. |
| `status` | string | no | Membership status, e.g. Member in Good Standing, Retired, Inactive. |
| `zip` | string | no | ZIP code or its beginning, e.g. 331. |

## Response


The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "...": "Fields returned by the data source",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Florida Attorneys",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl "https://api.dataguru.cc/api/v1/florida/attorneys?last_name=Garcia&city=Miami&page_size=5" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY"
```

## Related APIs

- [California Attorneys](../../legal/california-attorneys/) (https://dataguru.cc/apis/california-attorneys/)
- [New York Attorneys](../../legal/new-york-attorneys/) (https://dataguru.cc/apis/new-york-attorneys/)
- [Pennsylvania Attorneys](../../legal/pennsylvania-attorneys/) (https://dataguru.cc/apis/pennsylvania-attorneys/)
- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [PDF to JSON](../../document-processing/pdf-parser/) (https://dataguru.cc/apis/pdf-parser/)
