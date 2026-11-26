# Monster Job Details API: Python example

Get the full details of a Monster.com job posting from its URL, including the job description, company, locations, salary, employment type, posting and expiry dates, and apply link.

A working Python example for the DataGuru **Monster Job Details API**, a Monster scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/monster-job-details/
- Documentation: https://dataguru.cc/documentation/monster-job-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/monster/jobs/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Monster Job Search](../../jobs-b2b/monster-job-search/) to find a `job_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `job_url` | string | yes | Full Monster job URL (e.g. https://www.monster.com/job-openings/product-manager-new-york-ny--cf3815a4-2c84-4bb4-a180-ae2e8eb7f8f1). |

## Response

Top-level fields: `job_id`, `title`, `url`, `company`, `location`, `locations`, `remote`, `salary`, `employment_types`, `date_posted`, `date_recency`, `short_description`, `apply_type`, `apply_url`, `promoted`, `description`, `description_html`, `company_description`, `company_logo`, `company_url`, `industry`, `reference_id`, `valid_through`, `status`, `created_date`, `modified_date`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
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
  "promoted": false,
  "description": "string",
  "description_html": "string",
  "company_description": "string",
  "company_logo": "string",
  "company_url": "https://example.com/...",
  "industry": "string",
  "reference_id": "1234567890",
  "valid_through": "string",
  "status": "string",
  "created_date": "2026-01-01T12:00:00Z",
  "modified_date": "2026-01-01T12:00:00Z",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Monster Job Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/monster/jobs/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"job_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
- [Crunchbase Organization Details](../../jobs-b2b/crunchbase-organization-details/) (https://dataguru.cc/apis/crunchbase-organization-details/)
