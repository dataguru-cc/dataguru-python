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

Top-level fields: `job_id`, `title`, `url`, `company`, `location`, `locations`, `workplace_type`, `remote`, `employment_types`, `date_posted`, `date_recency`, `short_description`, `description`, `apply_url`, `status`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "job_id": "ec2283ab-ae09-4b1b-ae5b-47e1f8757442",
  "title": "Product Manager - Category Merchandise (Truck-Jeep/Hot Rod Accessories/ Oil-Chemicals)",
  "url": "https://www.monster.com/job-openings/product-manager-category-merchandise-truck-jeep-hot-rod-accessories-oil-chemicals-watervliet-mi--ec2283ab-ae09-4b1b-ae5b-47e1f8757442",
  "company": "Lane Automotive",
  "location": "Watervliet, MI",
  "locations": [
    {
      "city": "Watervliet",
      "region": "MI",
      "country": "US",
      "display": "Watervliet, MI"
    }
  ],
  "employment_types": [
    "other"
  ],
  "date_posted": "2026-12-08T05:48:18.988Z",
  "date_recency": "7 days ago",
  "short_description": "Determine stocking levels for new and current SKUs and brands, using trend analysis, vendor input, and category insights to ensure the right products are available for customers. Lane Automotive Values: Integrity : Be g",
  "apply_url": "https://www.monster.com/job-openings/product-manager-category-merchandise-truck-jeep-hot-rod-accessories-oil-chemicals-watervliet-mi--ec2283ab-ae09-4b1b-ae5b-47e1f8757442",
  "description": "Determine stocking levels for new and current SKUs and brands, using trend analysis, vendor input, and category insights to ensure the right products are available for customers. Lane Automotive Values: Integrity : Be g",
  "status": "active",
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
