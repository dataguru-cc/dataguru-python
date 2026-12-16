# LinkedIn Job API: Python example

Scrape a LinkedIn job posting for title, company, location, workplace type, seniority, employment type, applicants, compensation and description.

A working Python example for the DataGuru **LinkedIn Job API**, a LinkedIn scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/linkedin-job/
- Documentation: https://dataguru.cc/documentation/linkedin-job/
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/job`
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
| `job_url` | string | yes | LinkedIn job URL or numeric job id, e.g. https://www.linkedin.com/jobs/view/3984521781 |

## Response

Top-level fields: `job_board_posting`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "job_board_posting": {
    "job_id": "4472384142",
    "job_title": "",
    "company_name": "Scribe",
    "company_url": "https://www.linkedin.com/company/scribehow",
    "workplace_type": "",
    "job_location": "San Francisco, CA",
    "posted_date": "1 week ago",
    "applicant_count": 200,
    "seniority_level": "Not Applicable",
    "employment_type": "Full-time",
    "job_function": "",
    "industries": "Software Development",
    "compensation_range": {
      "currency": "USD",
      "base_salary_min": 140000,
      "base_salary_max": 165000
    },
    "job_description_text": "About Scribe\n\nScribe is where exceptional people come to do the best work of their careers. More than 94% of the Fortune 500 use Scribe to own their specialized intelligence: the unique way their teams work, decide, and get things done. Our Specialized Intelligence platform automatically captures how work happens and turns it into a living asset for people and AI agents.\n\nWe're growing fast…",
    "url": "https://www.linkedin.com/jobs/view/4472384142"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Job",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/job" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"job_url": "https://www.linkedin.com/jobs/view/<job-id>"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
