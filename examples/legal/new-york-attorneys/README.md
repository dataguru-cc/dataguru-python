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
  "results": [
    {
      "name": {
        "suffix": "Jr",
        "full_name": "John A. Lindholm Jr",
        "last_name": "Lindholm",
        "first_name": "John",
        "middle_name": "A."
      },
      "source": {
        "url": "https://data.ny.gov/d/eqw2-r5nb",
        "name": "NYS Attorney Registrations (data.ny.gov)"
      },
      "contact": {
        "fax": null,
        "email": null,
        "phone": "+1 555-0100",
        "address": {
          "zip": "12601-4014",
          "city": "Poughkeepsie",
          "full": "OUIMETTE GOLDSTEIN & ANDREWS, 88 MARKET ST, Poughkeepsie, NY 12601-4014",
          "state": "NY",
          "county": "Dutchess",
          "country": "United States",
          "country_code": "US",
          "organization": "OUIMETTE GOLDSTEIN & ANDREWS",
          "street_lines": [
            "88 MARKET ST"
          ]
        },
        "website": null
      },
      "license": {
        "status": "Currently registered",
        "is_active": true,
        "admission_year": 1984,
        "next_registration": "Oct 2028",
        "judicial_department": "3"
      },
      "bar_number": "1921386",
      "law_school": {
        "name": "UNION UNIV-ALBANY LAW"
      },
      "profile_url": null,
      "jurisdiction": "NY"
    },
    {
      "name": {
        "suffix": "Jr",
        "full_name": "John Martin Floegel Jr",
        "last_name": "Floegel",
        "first_name": "John",
        "middle_name": "Martin"
      },
      "source": {
        "url": "https://data.ny.gov/d/eqw2-r5nb",
        "name": "NYS Attorney Registrations (data.ny.gov)"
      },
      "contact": {
        "fax": null,
        "email": null,
        "phone": "+1 555-0100",
        "address": {
          "zip": "11776-2590",
          "city": "Port Jefferson Station",
          "full": "GTOWN PARTNERS LLC, 4699 NESCONSET HWY, Port Jefferson Station, NY 11776-2590",
          "state": "NY",
          "county": "Suffolk",
          "country": "United States",
          "country_code": "US",
          "organization": "GTOWN PARTNERS LLC",
          "street_lines": [
            "4699 NESCONSET HWY"
          ]
        },
        "website": null
      },
      "license": {
        "status": "Currently registered",
        "is_active": true,
        "admission_year": 1991,
        "next_registration": "Apr 2027",
        "judicial_department": "2"
      },
      "bar_number": "2382703",
      "law_school": {
        "name": "UNIVERSITY PENNSYLVANIA"
      },
      "profile_url": null,
      "jurisdiction": "NY"
    }
  ],
  "count": 436277,
  "page": 1,
  "page_size": 2,
  "total_pages": 218139,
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
- [Florida Attorneys](../../legal/florida-attorneys/) (https://dataguru.cc/apis/florida-attorneys/)
- [Texas Attorneys](../../legal/texas-attorneys/) (https://dataguru.cc/apis/texas-attorneys/)
- [Pennsylvania Attorneys](../../legal/pennsylvania-attorneys/) (https://dataguru.cc/apis/pennsylvania-attorneys/)
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
