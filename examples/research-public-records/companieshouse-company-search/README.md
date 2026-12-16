# Companies House Company Search API: Python example

Search the UK Companies House register by company name or number and get matching companies with their company number, incorporation or dissolution date, registered office address and matching previous names.

A working Python example for the DataGuru **Companies House Company Search API**, a Companies House scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/companieshouse-company-search/
- Documentation: https://dataguru.cc/documentation/companieshouse-company-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/companieshouse/companies/search`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of companies to return (1-100). Default: `20`. |
| `query` | string | yes | Company name or number, e.g. "bp" or "00102498". |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `search_url`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "bp",
  "total_results": 6878,
  "returned_results": 20,
  "search_url": "https://find-and-update.company-information.service.gov.uk/search/companies?q=bp",
  "results": [
    {
      "company_number": "SC725848",
      "name": "ABERDEEN CITY ENERGY LIMITED",
      "url": "https://find-and-update.company-information.service.gov.uk/company/SC725848",
      "description": "SC725848 - Incorporated on 10 March 2022",
      "incorporated_on": "10 March 2022",
      "dissolved_on": null,
      "dissolved": false,
      "address": "C/O Johnston Carmichael Bishop's Court, 29 Albyn Place, Aberdeen, Aberdeenshire, Scotland, AB10 1YL",
      "matching_previous_names": [
        "BP ABERDEEN HYDROGEN ENERGY LIMITED"
      ],
      "position": 1
    },
    {
      "company_number": "10041931",
      "name": "ASHTEAD TECHNOLOGY MIDCO LIMITED",
      "url": "https://find-and-update.company-information.service.gov.uk/company/10041931",
      "description": "10041931 - Incorporated on 3 March 2016",
      "incorporated_on": "3 March 2016",
      "dissolved_on": null,
      "dissolved": false,
      "address": "1 Gateshead Close, Sunderland Road, Sandy, Bedfordshire, England, SG19 1RS",
      "matching_previous_names": [
        "BP INV2 PLEDGECO LTD"
      ],
      "position": 2
    },
    {
      "company_number": "12098424",
      "name": "BP ABSTRACT SOFTWARE PROJECTS LTD",
      "url": "https://find-and-update.company-information.service.gov.uk/company/12098424",
      "description": "12098424 - Dissolved on 22 September 2026",
      "incorporated_on": null,
      "dissolved_on": "22 September 2026",
      "dissolved": true,
      "address": "134 Swarcliffe Avenue, Leeds, England, LS14 5NH",
      "matching_previous_names": [],
      "position": 4
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Companies House Company Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/companieshouse/companies/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bp"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
