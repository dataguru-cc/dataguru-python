# California Attorneys API: Python example

Search licensed attorneys of the State Bar of California by bar number, name, location, practice area or law school. Returns license status, admission date, contact details, practice areas, languages, certified specialties and disciplinary history.

A working Python example for the DataGuru **California Attorneys API**, a CA State Bar scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/california-attorneys/
- Documentation: https://dataguru.cc/documentation/california-attorneys/
- Endpoint: `GET https://api.dataguru.cc/api/v1/california/attorneys`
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
| `bar_number` | string | no | State Bar number, e.g. 115321. |
| `city` | string | no | City of the registered address, e.g. Los Angeles. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `law_school` | string | no | Part of the law school name, e.g. Stanford. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `practice_area` | string | no | Exact practice area as listed by the State Bar, e.g. Immigration. |
| `q` | string | no | Free-text search across name, firm, city, practice areas, law school and bar number. |
| `state` | string | no | Two-letter state of the registered address, e.g. CA. |
| `zip` | string | no | ZIP code or its beginning, e.g. 900. |

## Response


The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "...": "Fields returned by the data source",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "California Attorneys",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl "https://api.dataguru.cc/api/v1/california/attorneys?last_name=Smith&city=San+Francisco&page_size=5" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY"
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [PDF to JSON](../../document-processing/pdf-parser/) (https://dataguru.cc/apis/pdf-parser/)
- [Bulk Resume Parser](../../document-processing/resume-parser/) (https://dataguru.cc/apis/resume-parser/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
