# Glassdoor Company Interviews API: Python example

Get a company's Glassdoor interview insights from its Glassdoor URL, including average difficulty, experience and source breakdowns, interview counts, company profile and recent interview reports.

A working Python example for the DataGuru **Glassdoor Company Interviews API**, a Glassdoor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/glassdoor-company-interviews/
- Documentation: https://dataguru.cc/documentation/glassdoor-company-interviews/
- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/interviews`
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
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm). The company's Reviews, Salary or Overview page URL also works. |

## Response

Top-level fields: `company`, `interview_count`, `question_count`, `average_difficulty`, `experience_counts`, `source_counts`, `newest_interview_date`, `interviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "company": {
    "employer_id": 0,
    "name": "string",
    "legal_name": "string",
    "url": "https://example.com/...",
    "website": "string",
    "headquarters": "string",
    "size": "string",
    "industry": "string",
    "sector": "string",
    "description": "string",
    "logo": "string"
  },
  "interview_count": 0,
  "question_count": 0,
  "average_difficulty": 0.0,
  "experience_counts": {},
  "source_counts": {},
  "newest_interview_date": "2026-01-01T12:00:00Z",
  "interviews": [
    {
      "interview_id": "1234567890",
      "job_title": "string",
      "location": "string",
      "date": "2026-01-01T12:00:00Z",
      "interview_date": "2026-01-01T12:00:00Z",
      "experience": "string",
      "difficulty": "string",
      "outcome": "string",
      "source": "string",
      "duration_days": 0,
      "process": "string",
      "questions": [
        "string"
      ],
      "helpful_count": 0,
      "featured": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Glassdoor Company Interviews",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/glassdoor/companies/interviews" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
- [Crunchbase Organization Details](../../jobs-b2b/crunchbase-organization-details/) (https://dataguru.cc/apis/crunchbase-organization-details/)
