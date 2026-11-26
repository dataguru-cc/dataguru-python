# Fiverr Gig Search API: Python example

Search Fiverr gigs by keyword and get matching services with titles, starting prices, delivery times, ratings, review counts, images, attributes and seller details.

A working Python example for the DataGuru **Fiverr Gig Search API**, a Fiverr scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/fiverr-gig-search/
- Documentation: https://dataguru.cc/documentation/fiverr-gig-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/fiverr/gigs/search`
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
| `limit` | integer | no | Maximum number of gigs to return (up to 96). Default: `24`. |
| `query` | string | yes | Service keywords, e.g. "logo design" |

## Response

Top-level fields: `query`, `search_url`, `total_results`, `returned_results`, `category`, `sub_category`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "search_url": "https://example.com/...",
  "total_results": 0,
  "returned_results": 0,
  "category": "string",
  "sub_category": "string",
  "results": [
    {
      "gig_id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "price": 0.0,
      "currency": "USD",
      "delivery_days": 0,
      "packages_count": 0,
      "rating": 0.0,
      "reviews_count": 0,
      "image": "string",
      "images": [
        "string"
      ],
      "is_pro": false,
      "is_promoted": false,
      "is_fiverr_choice": false,
      "offers_consultation": false,
      "category_id": 0,
      "sub_category_id": 0,
      "attributes": {},
      "seller": {
        "username": "string",
        "display_name": "string",
        "url": "https://example.com/...",
        "level": "string",
        "country_code": "string",
        "is_online": false,
        "rating": 0.0,
        "reviews_count": 0,
        "languages": [
          "string"
        ],
        "hourly_rate": 0.0,
        "image": "string"
      },
      "position": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Fiverr Gig Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/fiverr/gigs/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "logo design"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
