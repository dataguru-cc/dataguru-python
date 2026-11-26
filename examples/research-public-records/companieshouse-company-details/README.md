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
  "company_number": "string",
  "name": "string",
  "url": "https://example.com/...",
  "status": "string",
  "status_detail": "string",
  "company_type": "string",
  "registered_office_address": "string",
  "creation_label": "string",
  "incorporated_on": "string",
  "dissolved_on": "string",
  "accounts": {
    "next_made_up_to": "string",
    "next_due_by": "string",
    "last_made_up_to": "string",
    "overdue": false,
    "text": "string"
  },
  "confirmation_statement": {
    "next_statement_date": "2026-01-01T12:00:00Z",
    "next_due_by": "string",
    "last_statement_date": "2026-01-01T12:00:00Z",
    "overdue": false,
    "text": "string"
  },
  "sic_codes": [
    {
      "code": "string",
      "description": "string"
    }
  ],
  "previous_names": [
    {
      "name": "string",
      "period": "string",
      "from": "string",
      "to": "string"
    }
  ],
  "notices": [
    "string"
  ],
  "fields": {},
  "officers": {
    "summary": "string",
    "total_active": 0,
    "total_inactive": 0,
    "items": [
      {
        "name": "string",
        "url": "https://example.com/...",
        "status": "string",
        "role": "string",
        "address": "string",
        "appointed_on": "string",
        "resigned_on": "string",
        "notified_on": "string",
        "ceased_on": "string",
        "date_of_birth": "string",
        "nationality": "string",
        "country_of_residence": "string",
        "occupation": "string",
        "natures_of_control": [
          "string"
        ],
        "fields": {}
      }
    ]
  },
  "persons_with_significant_control": {
    "summary": "string",
    "total_active": 0,
    "total_inactive": 0,
    "items": [
      {
        "name": "string",
        "url": "https://example.com/...",
        "status": "string",
        "role": "string",
        "address": "string",
        "appointed_on": "string",
        "resigned_on": "string",
        "notified_on": "string",
        "ceased_on": "string",
        "date_of_birth": "string",
        "nationality": "string",
        "country_of_residence": "string",
        "occupation": "string",
        "natures_of_control": [
          "string"
        ],
        "fields": {}
      }
    ]
  },
  "filing_history": {
    "items": [
      {
        "date": "2026-01-01T12:00:00Z",
        "type": "string",
        "description": "string",
        "document_url": "https://example.com/...",
        "pages": 0
      }
    ]
  },
  "sections_unavailable": [
    "string"
  ],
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
