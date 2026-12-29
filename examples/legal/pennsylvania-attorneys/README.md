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
  "results": [
    {
      "name": {
        "suffix": "Jr.",
        "full_name": "John Edward Shields, Jr.",
        "last_name": "Shields",
        "first_name": "John",
        "middle_name": "Edward"
      },
      "source": {
        "url": "https://www.padisciplinaryboard.org/for-the-public/find-attorney",
        "name": "The Disciplinary Board of the Supreme Court of Pennsylvania"
      },
      "contact": {
        "fax": "+1 555-0100",
        "email": null,
        "phone": "+1 555-0100",
        "mobile": null,
        "address": {
          "zip": "06492",
          "city": "Wallingford",
          "full": "The Law Office of John E. Shields, Jr. Esq. LLC, 36 POMEROY AVE, Wallingford, CT 06492",
          "state": "CT",
          "county": "Out of State",
          "country": "United States",
          "country_code": "US",
          "organization": "The Law Office of John E. Shields, Jr. Esq. LLC",
          "street_lines": [
            "36 POMEROY AVE"
          ]
        },
        "website": null,
        "other_phone": "+1 555-0100"
      },
      "license": {
        "status": "Active",
        "is_active": true,
        "admission_date": "1985-11-22",
        "admission_year": 1985
      },
      "bar_number": "45393",
      "law_school": {
        "name": null
      },
      "profile_url": "https://www.padisciplinaryboard.org/for-the-public/find-attorney/attorney-detail/45393",
      "jurisdiction": "PA",
      "disciplinary_district": "Out of State",
      "has_public_discipline": false,
      "professional_liability_insurance": "I do not maintain professional liability insurance pursuant to the provisions of Rule of Professional Conduct 1.4(c), but I do have private clients and/or potential exposure to malpractice actions. I am aware of my obligation to notify clients under Rule of Professional Conduct 1.4(c)."
    },
    {
      "name": {
        "suffix": "III",
        "full_name": "Allan Jacob Aigeldinger, III",
        "last_name": "Aigeldinger",
        "first_name": "Allan",
        "middle_name": "Jacob"
      },
      "source": {
        "url": "https://www.padisciplinaryboard.org/for-the-public/find-attorney",
        "name": "The Disciplinary Board of the Supreme Court of Pennsylvania"
      },
      "contact": {
        "fax": "+1 555-0100",
        "email": null,
        "phone": "+1 555-0100",
        "mobile": null,
        "address": {
          "zip": "19103-3149",
          "city": "Philadelphia",
          "full": "Law Offices of Craig A. Altman, PC, 19 S 21ST STREET, Philadelphia, PA 19103-3149",
          "state": "PA",
          "county": "Philadelphia",
          "country": "United States",
          "country_code": "US",
          "organization": "Law Offices of Craig A. Altman, PC",
          "street_lines": [
            "19 S 21ST STREET"
          ]
        },
        "website": null,
        "other_phone": null
      },
      "license": {
        "status": "Active",
        "is_active": true,
        "admission_date": "1994-11-21",
        "admission_year": 1994
      },
      "bar_number": "72739",
      "law_school": {
        "name": null
      },
      "profile_url": "https://www.padisciplinaryboard.org/for-the-public/find-attorney/attorney-detail/72739",
      "jurisdiction": "PA",
      "disciplinary_district": "District 1",
      "has_public_discipline": false,
      "professional_liability_insurance": "I maintain, either individually or through my firm, professional liability insurance of at least $100,000 per occurrence and $300,000 in the aggregate per year as set forth in Rule of Professional Conduct 1.4(c)."
    }
  ],
  "count": 135326,
  "page": 1,
  "page_size": 2,
  "total_pages": 67663,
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
- [Texas Attorneys](../../legal/texas-attorneys/) (https://dataguru.cc/apis/texas-attorneys/)
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
