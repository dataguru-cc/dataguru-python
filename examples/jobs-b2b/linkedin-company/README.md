# LinkedIn Company API: Python example

Scrape a LinkedIn company page for name, website, industry, headquarters, size, employee count and affiliated pages.

A working Python example for the DataGuru **LinkedIn Company API**, a LinkedIn scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/linkedin-company/
- Documentation: https://dataguru.cc/documentation/linkedin-company/
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/company`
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
| `company_url` | string | yes | LinkedIn company URL or vanity slug, e.g. https://www.linkedin.com/company/stripe |

## Response

Top-level fields: `company_page`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "company_page": {
    "vanity_name": "string",
    "official_company_name": "string",
    "website": "string",
    "industry": "string",
    "headquarters_address": "string",
    "founded_year": 0,
    "company_type": "string",
    "company_size_bracket": "string",
    "exact_employee_count_on_linkedin": 0,
    "follower_count": 0,
    "employee_headcount_growth_rate_pct": 0.0,
    "specialties": [
      "string"
    ],
    "affiliated_pages": [
      "string"
    ],
    "slogan": "string",
    "description": "string",
    "logo_url": "https://example.com/...",
    "url": "https://example.com/..."
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Company",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/company" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.linkedin.com/company/stripe"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
