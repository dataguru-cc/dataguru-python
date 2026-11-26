# Glassdoor Company Salaries API: Python example

Get a company's Glassdoor salary report from its Glassdoor URL, with base and total pay percentiles for its most-reported job titles, salary counts and company profile.

A working Python example for the DataGuru **Glassdoor Company Salaries API**, a Glassdoor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/glassdoor-company-salaries/
- Documentation: https://dataguru.cc/documentation/glassdoor-company-salaries/
- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/salaries`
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
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm). The company's Reviews, Interview or Overview page URL also works. |

## Response

Top-level fields: `company`, `location`, `pay_period`, `salary_count`, `job_title_count`, `salaries`, plus `_metadata`.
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
  "location": "string",
  "pay_period": "string",
  "salary_count": 0,
  "job_title_count": 0,
  "salaries": [
    {
      "job_title": "string",
      "job_title_id": 0,
      "salary_count": 0,
      "currency": "USD",
      "base_pay": {
        "p10": 0.0,
        "p25": 0.0,
        "p50": 0.0,
        "p75": 0.0,
        "p90": 0.0
      },
      "total_pay": {
        "p10": 0.0,
        "p25": 0.0,
        "p50": 0.0,
        "p75": 0.0,
        "p90": 0.0
      },
      "median_base_pay": 0.0,
      "median_total_pay": 0.0,
      "most_recent": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Glassdoor Company Salaries",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/glassdoor/companies/salaries" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
- [Crunchbase Organization Details](../../jobs-b2b/crunchbase-organization-details/) (https://dataguru.cc/apis/crunchbase-organization-details/)
