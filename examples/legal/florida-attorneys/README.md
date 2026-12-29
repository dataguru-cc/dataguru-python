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
  "results": [
    {
      "name": {
        "suffix": "IV",
        "full_name": "Gerald Don Nelson Bryant IV",
        "last_name": "Bryant",
        "first_name": "Gerald",
        "middle_name": "Don Nelson"
      },
      "source": {
        "url": "https://www.floridabar.org/directories/find-mbr/",
        "name": "The Florida Bar member directory"
      },
      "contact": {
        "fax": "+1 555-0100",
        "email": "name@example.com",
        "phone": "+1 555-0100",
        "mobile": "+1 555-0100",
        "address": {
          "zip": "32301-1839",
          "city": "Tallahassee",
          "full": "Pennington,moore Wilkinson Bell Et Al, 215 S Monroe St Fl 2, Tallahassee, FL 32301-1839",
          "state": "FL",
          "county": null,
          "country": "United States",
          "country_code": "US",
          "organization": "Pennington,moore Wilkinson Bell Et Al",
          "street_lines": [
            "215 S Monroe St Fl 2"
          ]
        },
        "website": null
      },
      "license": {
        "status": "Member in Good Standing",
        "is_active": true,
        "eligibility": "Eligible to Practice Law in Florida",
        "admission_year": null
      },
      "bar_number": "58288",
      "law_school": {
        "name": null
      },
      "profile_url": "https://www.floridabar.org/directories/find-mbr/profile/?num=58288",
      "jurisdiction": "FL"
    },
    {
      "name": {
        "suffix": "Jr.",
        "full_name": "Frank Anthony Buczynski Jr.",
        "last_name": "Buczynski",
        "first_name": "Frank",
        "middle_name": "Anthony"
      },
      "source": {
        "url": "https://www.floridabar.org/directories/find-mbr/",
        "name": "The Florida Bar member directory"
      },
      "contact": {
        "fax": "+1 555-0100",
        "email": "name@example.com",
        "phone": "+1 555-0100",
        "mobile": "+1 555-0100",
        "address": {
          "zip": "08731-5836",
          "city": "Forked River",
          "full": "Benchmark Resolution Services, LLC, 1218 Andover Rd, Forked River, NJ 08731-5836",
          "state": "NJ",
          "county": null,
          "country": "United States",
          "country_code": "US",
          "organization": "Benchmark Resolution Services, LLC",
          "street_lines": [
            "1218 Andover Rd"
          ]
        },
        "website": null
      },
      "license": {
        "status": "Elected Status: Inactive",
        "is_active": false,
        "eligibility": "Not Eligible to Practice Law in Florida",
        "admission_year": null
      },
      "bar_number": "227676",
      "law_school": {
        "name": null
      },
      "profile_url": "https://www.floridabar.org/directories/find-mbr/profile/?num=227676",
      "jurisdiction": "FL"
    }
  ],
  "count": 140907,
  "page": 1,
  "page_size": 2,
  "total_pages": 70454,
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
- [Texas Attorneys](../../legal/texas-attorneys/) (https://dataguru.cc/apis/texas-attorneys/)
- [Pennsylvania Attorneys](../../legal/pennsylvania-attorneys/) (https://dataguru.cc/apis/pennsylvania-attorneys/)
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
