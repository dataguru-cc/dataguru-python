# OpenCorporates Company Details API: Python example

Get a company's OpenCorporates record, including number, status, type, jurisdiction, registered address, agent, industry codes, previous names, controlling and parent companies, subsidiaries, branches, control statements, trademarks, gazette notices and similarly named companies.

A working Python example for the DataGuru **OpenCorporates Company Details API**, a OpenCorporates scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/opencorporates-company-details/
- Documentation: https://dataguru.cc/documentation/opencorporates-company-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/opencorporates/companies/details`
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
| `company_url` | string | yes | Full OpenCorporates company URL (e.g. https://opencorporates.com/companies/gb/00002065). |

## Response

Top-level fields: `url`, `jurisdiction_code`, `company_number`, `name`, `jurisdiction`, `status`, `company_type`, `incorporation_date`, `dissolution_date`, `branch`, `registered_address`, `agent_name`, `agent_address`, `controlling_company`, `other_identifiers`, `industry_codes`, `previous_names`, `alternative_names`, `latest_accounts_date`, `annual_return_last_made_up_date`, `officers_count`, `inactive_officers_count`, `attributes`, `login_required_fields`, `summary`, `record_groups`, `data_sections`, `similarly_named_total`, `similarly_named_companies`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://example.com/...",
  "jurisdiction_code": "string",
  "company_number": "string",
  "name": "string",
  "jurisdiction": "string",
  "status": "string",
  "company_type": "string",
  "incorporation_date": "2026-01-01T12:00:00Z",
  "dissolution_date": "2026-01-01T12:00:00Z",
  "branch": "string",
  "registered_address": {
    "lines": [
      "string"
    ],
    "full": "string"
  },
  "agent_name": "string",
  "agent_address": "string",
  "controlling_company": {
    "name": "string",
    "url": "https://example.com/...",
    "jurisdiction_code": "string",
    "jurisdiction": "string",
    "company_number": "string",
    "inactive": false,
    "status_tags": [
      "string"
    ],
    "is_branch": false
  },
  "other_identifiers": [
    {
      "label": "string",
      "system": "string",
      "identifier": "string"
    }
  ],
  "industry_codes": [
    "string"
  ],
  "previous_names": [
    "string"
  ],
  "alternative_names": [
    "string"
  ],
  "latest_accounts_date": "2026-01-01T12:00:00Z",
  "annual_return_last_made_up_date": "2026-01-01T12:00:00Z",
  "officers_count": 0,
  "inactive_officers_count": 0,
  "attributes": {},
  "login_required_fields": [
    "string"
  ],
  "summary": "string",
  "record_groups": [
    {
      "id": "1234567890",
      "heading": "string",
      "summary": "string",
      "total_records": 0,
      "items": [
        {
          "title": "string",
          "description": "string",
          "date": "2026-01-01T12:00:00Z",
          "url": "https://example.com/..."
        }
      ]
    }
  ],
  "data_sections": [
    {
      "id": "1234567890",
      "heading": "string",
      "columns": [
        "string"
      ],
      "total_records": 0,
      "see_all_url": "https://example.com/...",
      "login_required": false,
      "rows": [
        {
          "values": {},
          "companies": [
            {
              "name": "string",
              "url": "https://example.com/...",
              "jurisdiction_code": "string",
              "jurisdiction": "string",
              "company_number": "string",
              "inactive": false,
              "status_tags": [
                "string"
              ],
              "is_branch": false
            }
          ],
          "details_url": "https://example.com/..."
        }
      ]
    }
  ],
  "similarly_named_total": 0,
  "similarly_named_companies": [
    {
      "name": "string",
      "url": "https://example.com/...",
      "jurisdiction_code": "string",
      "jurisdiction": "string",
      "company_number": "string",
      "inactive": false,
      "status_tags": [
        "string"
      ],
      "is_branch": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenCorporates Company Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opencorporates/companies/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://opencorporates.com/companies/gb/00002065"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
