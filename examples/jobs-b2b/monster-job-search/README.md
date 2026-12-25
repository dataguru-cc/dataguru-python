# Monster Job Search API: Python example

Search Monster.com job listings by keyword and location and get matching jobs with titles, companies, locations, salaries, employment types, posting dates, summaries and apply links.

A working Python example for the DataGuru **Monster Job Search API**, a Monster scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/monster-job-search/
- Documentation: https://dataguru.cc/documentation/monster-job-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/monster/jobs/search`
- Price: $0.0018 per successful request ($1.80 per 1,000). New accounts get $1.00 of free credit.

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

Top-level fields: `query`, `location`, `search_url`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "product manager",
  "location": "United States",
  "search_url": "https://www.monster.com/jobs/search?q=product+manager&page=1",
  "total_results": 187597,
  "returned_results": 20,
  "results": [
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
      "apply_url": "https://www.monster.com/job-openings/product-manager-category-merchandise-truck-jeep-hot-rod-accessories-oil-chemicals-watervliet-mi--ec2283ab-ae09-4b1b-ae5b-47e1f8757442"
    },
    {
      "job_id": "e7259868-d5c6-49f2-87fb-7231f45f6ee8",
      "title": "Technical Product Manager",
      "url": "https://www.monster.com/job-openings/technical-product-manager-weymouth-ma--e7259868-d5c6-49f2-87fb-7231f45f6ee8",
      "company": "Electroswitch Switches & Relays",
      "location": "Weymouth, MA",
      "locations": [
        {
          "city": "Weymouth",
          "region": "MA",
          "country": "US",
          "display": "Weymouth, MA"
        }
      ],
      "workplace_type": "ONSITE",
      "remote": "onsite",
      "employment_types": [
        "full time",
        "other"
      ],
      "date_posted": "2026-07-20T15:50:06.352Z",
      "date_recency": "4 months ago",
      "short_description": "Electroswitch is a leading provider of switching, monitoring, and control solutions for the power industry, serving the utility, industrial power, and defense markets worldwide. This role provides technical and commerci",
      "apply_url": "https://www.monster.com/job-openings/technical-product-manager-weymouth-ma--e7259868-d5c6-49f2-87fb-7231f45f6ee8"
    },
    {
      "job_id": "d764d9cb-bbcd-4a4b-80eb-86b2b5bf427e",
      "title": "Sr Manager Digital Product Management",
      "url": "https://www.monster.com/job-openings/sr-manager-digital-product-management-austin-tx--d764d9cb-bbcd-4a4b-80eb-86b2b5bf427e",
      "company": "Confidential",
      "location": "Austin, TX",
      "locations": [
        {
          "city": "Austin",
          "region": "TX",
          "country": "US",
          "display": "Austin, TX"
        }
      ],
      "workplace_type": "REMOTE",
      "remote": "remote",
      "employment_types": [
        "contract"
      ],
      "date_posted": "2026-12-02T21:45:58.108Z",
      "date_recency": "12 days ago",
      "short_description": "This is a hands-on delivery role: turning an approved offer and roadmap into coordinated, on-time delivery across the account open, money movement, trading, data delivery, statements, and service and operations workstre",
      "apply_url": "https://www.monster.com/job-openings/sr-manager-digital-product-management-austin-tx--d764d9cb-bbcd-4a4b-80eb-86b2b5bf427e"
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
