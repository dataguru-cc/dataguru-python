# Companies House Company Details API: Python example

Get a UK company's Companies House record, including status, type, registered office, incorporation date, accounts and confirmation statement dates, SIC codes, previous names, officers, persons with significant control and recent filing history.

A working Python example for the DataGuru **Companies House Company Details API**, a Companies House scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/companieshouse-company-details/
- Documentation: https://dataguru.cc/documentation/companieshouse-company-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/companieshouse/companies/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `company_url` | string | yes | Companies House company URL (e.g. https://find-and-update.company-information.service.gov.uk/company/00002065) or a company number such as 00002065 or SC725848. |

## Response

Top-level fields: `company_number`, `name`, `url`, `status`, `status_detail`, `company_type`, `registered_office_address`, `creation_label`, `incorporated_on`, `dissolved_on`, `accounts`, `confirmation_statement`, `sic_codes`, `previous_names`, `notices`, `fields`, `officers`, `persons_with_significant_control`, `filing_history`, `sections_unavailable`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "company_number": "00445790",
  "name": "TESCO PLC",
  "url": "https://find-and-update.company-information.service.gov.uk/company/00445790",
  "status": "Active",
  "status_detail": null,
  "company_type": "Public limited Company",
  "registered_office_address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
  "creation_label": "Incorporated on",
  "incorporated_on": "27 November 1947",
  "dissolved_on": null,
  "accounts": {
    "next_made_up_to": "26 February 2027",
    "next_due_by": "26 August 2027",
    "last_made_up_to": "28 February 2026",
    "overdue": false,
    "text": "Accounts Next accounts made up to 26 February 2027 due by 26 August 2027 Last accounts made up to 28 February 2026"
  },
  "confirmation_statement": {
    "next_statement_date": "18 June 2027",
    "next_due_by": "2 July 2027",
    "last_statement_date": "18 June 2026",
    "overdue": false,
    "text": "Confirmation statement Next statement date 18 June 2027 due by 2 July 2027 Last statement dated 18 June 2026"
  },
  "sic_codes": [
    {
      "code": "47110",
      "description": "Retail sale in non-specialised stores with food, beverages or tobacco predominating"
    }
  ],
  "previous_names": [
    {
      "name": "TESCO STORES (HOLDINGS) PUBLIC LIMITED COMPANY",
      "period": "14 Dec 1981 - 25 Aug 1983",
      "from": "14 Dec 1981",
      "to": "25 Aug 1983"
    },
    {
      "name": "TESCO STORES (HOLDINGS) LIMITED",
      "period": "27 Nov 1947 - 14 Dec 1981",
      "from": "27 Nov 1947",
      "to": "14 Dec 1981"
    }
  ],
  "notices": [],
  "fields": {
    "Registered office address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
    "Company status": "Active",
    "Company type": "Public limited Company",
    "Incorporated on": "27 November 1947"
  },
  "officers": {
    "summary": "75 officers / 63 resignations",
    "total_active": 75,
    "total_inactive": 63,
    "items": [
      {
        "name": "BECKER, Wendy Mira",
        "url": "https://find-and-update.company-information.service.gov.uk/officers/RAeJeBL4UWpXdvRWY8_J0yfnY98/appointments",
        "status": "Active",
        "role": "Director",
        "address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
        "appointed_on": "1 November 2026",
        "resigned_on": null,
        "notified_on": null,
        "ceased_on": null,
        "date_of_birth": "November 1965",
        "nationality": "British",
        "country_of_residence": "United Kingdom",
        "occupation": null,
        "fields": {
          "Correspondence address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
          "Role": "Director",
          "Date of birth": "November 1965",
          "Appointed on": "1 November 2026",
          "Nationality": "British",
          "Place of residence": "United Kingdom",
          "Identity verification status": "Verification requirements complete"
        }
      },
      {
        "name": "AGER, Rowley Stuart",
        "url": "https://find-and-update.company-information.service.gov.uk/officers/j-dcXUaiZA5jFA343l9fwukxVfs/appointments",
        "status": "Resigned",
        "role": "Director",
        "address": "Tesco House, Delamare Road, Cheshunt, Hertfordshire, EN8 9SL",
        "appointed_on": "5 October 1992",
        "resigned_on": "27 February 2004",
        "notified_on": null,
        "ceased_on": null,
        "date_of_birth": "July 1945",
        "nationality": "British",
        "country_of_residence": "United Kingdom",
        "occupation": null,
        "fields": {
          "Correspondence address": "Tesco House, Delamare Road, Cheshunt, Hertfordshire, EN8 9SL",
          "Role": "Director",
          "Date of birth": "July 1945",
          "Appointed on": "5 October 1992",
          "Resigned on": "27 February 2004",
          "Nationality": "British",
          "Place of residence": "United Kingdom"
        }
      }
    ]
  },
  "persons_with_significant_control": {
    "summary": null,
    "total_active": null,
    "total_inactive": null,
    "items": []
  },
  "filing_history": {
    "items": [
      {
        "date": "24 Nov 2026",
        "type": "SH06",
        "description": "Cancellation of shares. Statement of capital on 23 November 2026 GBP 394,736,734.71",
        "document_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzU1NzY4MTAxM2FkaXF6a2N4/document?format=pdf&download=0",
        "pages": 4
      },
      {
        "date": "24 Nov 2026",
        "type": "SH06",
        "description": "Cancellation of shares. Statement of capital on 2 November 2026 GBP 394,736,839.91",
        "document_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzU1NjU0MTg0NWFkaXF6a2N4/document?format=pdf&download=0",
        "pages": 4
      }
    ]
  },
  "sections_unavailable": [],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Companies House Company Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/companieshouse/companies/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://find-and-update.company-information.service.gov.uk/company/00002065"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
