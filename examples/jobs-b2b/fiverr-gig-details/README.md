# Fiverr Gig Details API: Python example

Get a Fiverr gig from its URL, including description, packages with prices and delivery times, gallery, FAQ, tags, rating breakdown, recent reviews and the seller's profile.

A working Python example for the DataGuru **Fiverr Gig Details API**, a Fiverr scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/fiverr-gig-details/
- Documentation: https://dataguru.cc/documentation/fiverr-gig-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/fiverr/gigs/details`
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
| `gig_url` | string | yes | Full Fiverr gig URL (e.g. https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design). |

## Response

Top-level fields: `gig_id`, `title`, `url`, `category`, `sub_category`, `description`, `price`, `currency`, `rating`, `reviews_count`, `orders_in_queue`, `saved_count`, `is_pro`, `packages`, `attributes`, `images`, `videos`, `faq`, `tags`, `summary`, `seller`, `reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "gig_id": "1234567890",
  "title": "string",
  "url": "https://example.com/...",
  "category": "string",
  "sub_category": "string",
  "description": "string",
  "price": 0.0,
  "currency": "USD",
  "rating": 0.0,
  "reviews_count": 0,
  "orders_in_queue": 0,
  "saved_count": 0,
  "is_pro": false,
  "packages": [
    {
      "id": 0,
      "title": "string",
      "description": "string",
      "price": 0.0,
      "delivery_days": 0.0,
      "revisions": 0,
      "unlimited_revisions": false,
      "features": [
        "string"
      ],
      "extra_fast_delivery": {
        "price": 0.0,
        "delivery_days": 0.0
      }
    }
  ],
  "attributes": {},
  "images": [
    "string"
  ],
  "videos": [
    "string"
  ],
  "faq": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "tags": [
    "string"
  ],
  "summary": [
    "string"
  ],
  "seller": {
    "username": "string",
    "display_name": "string",
    "url": "https://example.com/...",
    "one_liner": "string",
    "description": "string",
    "level": "string",
    "country_code": "string",
    "languages": [
      {
        "code": "string",
        "level": "string"
      }
    ],
    "member_since": "string",
    "response_time_hours": 0,
    "last_delivery": "string",
    "rating": 0.0,
    "reviews_count": 0,
    "completed_orders": 0,
    "is_pro": false,
    "is_verified": false,
    "is_on_vacation": false,
    "hourly_rate": 0.0,
    "skills": [
      "string"
    ],
    "certifications": [
      {
        "name": "string",
        "issuer": "string",
        "year": 0
      }
    ],
    "image": "string"
  },
  "reviews": {
    "average_rating": 0.0,
    "total_count": 0,
    "breakdown": {},
    "communication": 0.0,
    "quality_of_delivery": 0.0,
    "value_for_money": 0.0,
    "recent": [
      {
        "id": "1234567890",
        "rating": 0.0,
        "comment": "string",
        "username": "string",
        "country": "string",
        "country_code": "string",
        "date": "2026-01-01T12:00:00Z",
        "price_range": "string",
        "order_duration": "string",
        "repeat_buyer": false
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Fiverr Gig Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/fiverr/gigs/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"gig_url": "https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
