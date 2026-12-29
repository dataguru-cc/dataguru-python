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
  "results": [
    {
      "name": {
        "suffix": "Jr",
        "full_name": "R. Edward Pfiester Jr",
        "last_name": "Pfiester",
        "first_name": "R.",
        "middle_name": "Edward"
      },
      "contact": {
        "fax": "+1 555-0100",
        "email": "name@example.com",
        "phone": "+1 555-0100",
        "address": {
          "zip": "90039-3707",
          "city": "Los Angeles",
          "full": "R Edward Pfiester Jr A Law Corporation, 2000 Riverside Dr, Los Angeles, CA 90039-3707",
          "state": "CA",
          "country": "US",
          "country_code": "US",
          "organization": "R Edward Pfiester Jr A Law Corporation",
          "street_lines": [
            "2000 Riverside Dr"
          ]
        },
        "website": "www.pfiesterlaw.com"
      },
      "license": {
        "status": "Active",
        "status_note": null,
        "admission_date": "1973-01-02",
        "secondary_status": null
      },
      "languages": {
        "by_staff": [
          "Spanish"
        ],
        "by_attorney": [
          "Spanish"
        ]
      },
      "bar_number": "55010",
      "cla_member": true,
      "law_school": {
        "name": "Univ of Texas SOL",
        "location": "Austin TX"
      },
      "profile_url": "https://apps.calbar.ca.gov/attorney/Licensee/Detail/55010",
      "cla_sections": [
        "Litigation"
      ],
      "consumer_alert": null,
      "practice_areas": [
        "Personal Injury"
      ],
      "search_listing": {
        "city": "Los Angeles",
        "listed_name": "Pfiester Jr, R. Edward",
        "admission_month": "January 1973"
      },
      "license_history": [],
      "state_bar_court_cases": [],
      "certified_legal_specialties": []
    },
    {
      "name": {
        "suffix": "Jr",
        "full_name": "Charles Edward Slyngstad Jr",
        "last_name": "Slyngstad",
        "first_name": "Charles",
        "middle_name": "Edward"
      },
      "contact": {
        "fax": "+1 555-0100",
        "email": "name@example.com",
        "phone": "+1 555-0100",
        "address": {
          "zip": "90071-2942",
          "city": "Los Angeles",
          "full": "Burke, Williams & Sorensen, LLP, 444 S Flower St Ste 4000, Los Angeles, CA 90071-2942",
          "state": "CA",
          "country": "US",
          "country_code": "US",
          "organization": "Burke",
          "street_lines": [
            "Williams & Sorensen",
            "LLP",
            "444 S Flower St Ste 4000"
          ]
        },
        "website": "www.bwslaw.com"
      },
      "license": {
        "status": "Active",
        "status_note": null,
        "admission_date": "1979-11-29",
        "secondary_status": null
      },
      "languages": {
        "by_staff": [
          "Spanish"
        ],
        "by_attorney": []
      },
      "bar_number": "89103",
      "cla_member": true,
      "law_school": {
        "name": "UC Hastings COL",
        "location": "San Francisco CA"
      },
      "profile_url": "https://apps.calbar.ca.gov/attorney/Licensee/Detail/89103",
      "cla_sections": [
        "Labor & Employment",
        "Litigation",
        "Privacy Law"
      ],
      "consumer_alert": null,
      "practice_areas": [
        "Appellate Practice",
        "Business Law",
        "Commercial Law",
        "Elder Law",
        "Government"
      ],
      "search_listing": {
        "city": "Los Angeles",
        "listed_name": "Slyngstad Jr, Charles Edward",
        "admission_month": "November 1979"
      },
      "license_history": [],
      "state_bar_court_cases": [],
      "certified_legal_specialties": [
        {
          "specialty": "Legal Malpractice Law",
          "certified_by": "State Bar of California"
        }
      ]
    }
  ],
  "count": 194517,
  "page": 1,
  "page_size": 2,
  "total_pages": 97259,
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

- [New York Attorneys](../../legal/new-york-attorneys/) (https://dataguru.cc/apis/new-york-attorneys/)
- [Florida Attorneys](../../legal/florida-attorneys/) (https://dataguru.cc/apis/florida-attorneys/)
- [Texas Attorneys](../../legal/texas-attorneys/) (https://dataguru.cc/apis/texas-attorneys/)
- [Pennsylvania Attorneys](../../legal/pennsylvania-attorneys/) (https://dataguru.cc/apis/pennsylvania-attorneys/)
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
