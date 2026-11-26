# ZoomInfo Company Search API: Python example

Search ZoomInfo by company name or keyword and get the top matching companies with their ZoomInfo IDs, profile URLs, websites, logos and headquarters, plus the top matching people with job titles and employers.

A working Python example for the DataGuru **ZoomInfo Company Search API**, a ZoomInfo scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/zoominfo-company-search/
- Documentation: https://dataguru.cc/documentation/zoominfo-company-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/zoominfo/companies/search`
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
| `query` | string | yes | Company name or keywords, e.g. "stripe" |

## Response

Top-level fields: `query`, `results_count`, `results`, `people_count`, `people`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "results_count": 0,
  "results": [
    {
      "position": 0,
      "company_id": "1234567890",
      "name": "string",
      "full_name": "string",
      "url": "https://example.com/...",
      "website": "string",
      "domain": "string",
      "logo": "string",
      "headquarters": {
        "city": "string",
        "state": "string",
        "country": "string",
        "full": "string"
      }
    }
  ],
  "people_count": 0,
  "people": [
    {
      "position": 0,
      "person_id": "1234567890",
      "name": "string",
      "first_name": "string",
      "last_name": "string",
      "job_title": "string",
      "company_name": "string",
      "country": "string",
      "picture": "string",
      "url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "ZoomInfo Company Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zoominfo/companies/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "stripe"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
