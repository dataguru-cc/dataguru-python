# Upwork Freelancer Search API: Python example

Search Upwork freelancers by skill or keyword and get matching talent with names, titles, hourly rates, Job Success Scores, badges, earnings, locations, skills and profile links.

A working Python example for the DataGuru **Upwork Freelancer Search API**, a Upwork scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/upwork-freelancer-search/
- Documentation: https://dataguru.cc/documentation/upwork-freelancer-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/upwork/freelancers/search`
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
| `limit` | integer | no | Maximum number of freelancers to return (up to 50). Default: `10`. |
| `query` | string | yes | Skill, job title or keywords, e.g. "react developer" |

## Response

Top-level fields: `query`, `search_url`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "search_url": "https://example.com/...",
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "freelancer_id": "1234567890",
      "name": "string",
      "title": "string",
      "url": "https://example.com/...",
      "description": "string",
      "location": {
        "city": "string",
        "state": "string",
        "country": "string",
        "country_code": "string",
        "timezone": "string",
        "display": "string"
      },
      "hourly_rate": 0.0,
      "currency": "USD",
      "job_success_score": 0.0,
      "badge": "string",
      "total_earnings": 0.0,
      "total_hours": 0.0,
      "total_jobs": 0,
      "skills": [
        "string"
      ],
      "portfolio_items": 0,
      "offers_consultations": false,
      "id_verified": false,
      "agency": {
        "name": "string",
        "url": "https://example.com/...",
        "logo": "string"
      },
      "photo": "string",
      "position": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Upwork Freelancer Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/upwork/freelancers/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "react developer"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
