# Upwork Freelancer Details API: Python example

Get an Upwork freelancer's public profile from its URL, including title, overview, hourly rate, Job Success Score, rating, hours and jobs worked, skills, agencies, portfolio and recent work history with client feedback.

A working Python example for the DataGuru **Upwork Freelancer Details API**, a Upwork scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/upwork-freelancer-details/
- Documentation: https://dataguru.cc/documentation/upwork-freelancer-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/upwork/freelancers/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Upwork Freelancer Search](../../jobs-b2b/upwork-freelancer-search/) to find a `profile_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full Upwork freelancer profile URL (e.g. https://www.upwork.com/freelancers/~017036bdae73929f68). |

## Response

Top-level fields: `freelancer_id`, `url`, `vanity_name`, `name`, `title`, `description`, `location`, `photo`, `video_url`, `hourly_rate`, `currency`, `job_success_score`, `badge`, `rating`, `total_feedback`, `total_hours`, `total_jobs`, `hourly_jobs`, `fixed_price_jobs`, `hire_again_percentage`, `member_since`, `last_worked_on`, `availability`, `id_verified`, `phone_verified`, `open_to_contract_to_hire`, `skills`, `specialized_profiles`, `categories`, `agencies`, `portfolio_total`, `portfolio`, `work_history`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "freelancer_id": "1234567890",
  "url": "https://example.com/...",
  "vanity_name": "string",
  "name": "string",
  "title": "string",
  "description": "string",
  "location": {
    "city": "string",
    "state": "string",
    "country": "string",
    "country_code": "string",
    "timezone": "string",
    "display": "string"
  },
  "photo": "string",
  "video_url": "https://example.com/...",
  "hourly_rate": 0.0,
  "currency": "USD",
  "job_success_score": 0.0,
  "badge": "string",
  "rating": 0.0,
  "total_feedback": 0,
  "total_hours": 0.0,
  "total_jobs": 0,
  "hourly_jobs": 0,
  "fixed_price_jobs": 0,
  "hire_again_percentage": 0.0,
  "member_since": "string",
  "last_worked_on": "string",
  "availability": "string",
  "id_verified": false,
  "phone_verified": false,
  "open_to_contract_to_hire": false,
  "skills": [
    "string"
  ],
  "specialized_profiles": [
    "string"
  ],
  "categories": [
    {
      "group": "string",
      "categories": [
        "string"
      ]
    }
  ],
  "agencies": [
    {
      "name": "string",
      "url": "https://example.com/...",
      "logo": "string",
      "rating": 0.0,
      "total_feedback": 0,
      "badge": "string"
    }
  ],
  "portfolio_total": 0,
  "portfolio": [
    {
      "title": "string",
      "description": "string",
      "thumbnail": "string",
      "project_url": "https://example.com/...",
      "video_url": "https://example.com/...",
      "completion_date": "2026-01-01T12:00:00Z",
      "skills": [
        "string"
      ]
    }
  ],
  "work_history": {
    "completed_total": 0,
    "completed": [
      {
        "title": "string",
        "contract_type": "string",
        "status": "string",
        "started_on": "string",
        "ended_on": "string",
        "total_hours": 0.0,
        "description": "string",
        "client_name": "string",
        "job_url": "https://example.com/...",
        "rating": 0.0,
        "client_feedback": "string",
        "freelancer_response": "string",
        "skills": [
          "string"
        ]
      }
    ],
    "in_progress_total": 0,
    "in_progress": [
      {
        "title": "string",
        "contract_type": "string",
        "status": "string",
        "started_on": "string",
        "ended_on": "string",
        "total_hours": 0.0,
        "description": "string",
        "client_name": "string",
        "job_url": "https://example.com/...",
        "rating": 0.0,
        "client_feedback": "string",
        "freelancer_response": "string",
        "skills": [
          "string"
        ]
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Upwork Freelancer Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/upwork/freelancers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
