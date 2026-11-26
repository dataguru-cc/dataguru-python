# Monster Job Search API: Python example

Search Monster.com job listings by keyword and location and get matching jobs with titles, companies, locations, salaries, employment types, posting dates, summaries and apply links.

A working Python example for the DataGuru **Monster Job Search API**, a Monster scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/monster-job-search/
- Documentation: https://dataguru.cc/documentation/monster-job-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/monster/jobs/search`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of jobs to return (up to 20). Default: `20`. |
| `location` | string | no | US city, state or ZIP code to search around, e.g. "New York, NY". Leave empty to search all of the US. |
| `query` | string | yes | Job title, skill or keywords, e.g. "product manager" |

## Response

Top-level fields: `query`, `location`, `search_url`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "location": "string",
  "search_url": "https://example.com/...",
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "job_id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "company": "string",
      "location": "string",
      "locations": [
        {
          "city": "string",
          "region": "string",
          "postal_code": "string",
          "country": "string",
          "display": "string",
          "latitude": 0.0,
          "longitude": 0.0
        }
      ],
      "remote": "string",
      "salary": {
        "min": 0.0,
        "max": 0.0,
        "currency": "USD",
        "unit": "string"
      },
      "employment_types": [
        "string"
      ],
      "date_posted": "string",
      "date_recency": "string",
      "short_description": "string",
      "apply_type": "string",
      "apply_url": "https://example.com/...",
      "promoted": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Monster Job Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/monster/jobs/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "product manager"}'
```

## Related APIs

- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
- [Crunchbase Organization Details](../../jobs-b2b/crunchbase-organization-details/) (https://dataguru.cc/apis/crunchbase-organization-details/)
