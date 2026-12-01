# TrustRadius Software Details API: Python example

Get a software product's TrustRadius profile and reviews from its URL, including score, rating and review counts, star distribution, vendor, categories, review insights with pros and cons, reviewer breakdowns, installations by industry and a page of reviews with reviewer details.

A working Python example for the DataGuru **TrustRadius Software Details API**, a TrustRadius scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/trustradius-software-details/
- Documentation: https://dataguru.cc/documentation/trustradius-software-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/trustradius/software/details`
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
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `page` | integer | no | Reviews page (10 reviews per page). Default: `1`. |
| `product_url` | string | yes | Full TrustRadius product URL (e.g. https://www.trustradius.com/products/hubspot-crm/reviews). |

## Response

Top-level fields: `product_id`, `name`, `slug`, `url`, `homepage`, `logo`, `vendor`, `categories`, `score`, `score_scale`, `ratings_count`, `review_count`, `star_distribution`, `review_insights`, `reviewer_company_sizes`, `reviewer_roles`, `reviewer_countries`, `installations`, `page`, `total_pages`, `reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "name": "string",
  "slug": "string",
  "url": "https://example.com/...",
  "homepage": "string",
  "logo": "string",
  "vendor": {
    "id": "1234567890",
    "name": "string",
    "homepage": "string",
    "logo": "string"
  },
  "categories": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "score": 0.0,
  "score_scale": 0,
  "ratings_count": 0,
  "review_count": 0,
  "star_distribution": {},
  "review_insights": {
    "title": "string",
    "based_on": "string",
    "summary": "string",
    "pros": [
      "string"
    ],
    "cons": [
      "string"
    ]
  },
  "reviewer_company_sizes": [
    {
      "value": "string",
      "count": 0
    }
  ],
  "reviewer_roles": [
    {
      "value": "string",
      "count": 0
    }
  ],
  "reviewer_countries": [
    {
      "value": "string",
      "count": 0
    }
  ],
  "installations": {
    "total": 0,
    "updated": "string",
    "by_industry": [
      {
        "industry": "string",
        "naics_code": "string",
        "companies": 0,
        "share_percent": 0.0
      }
    ]
  },
  "page": 0,
  "total_pages": 0,
  "reviews": [
    {
      "id": "1234567890",
      "url": "https://example.com/...",
      "title": "string",
      "rating": 0.0,
      "date": "2026-01-01T12:00:00Z",
      "source": "string",
      "verification": "string",
      "use_cases": "string",
      "pros": [
        "string"
      ],
      "cons": [
        "string"
      ],
      "likelihood_to_recommend": "string",
      "other_answers": {},
      "reviewer": {
        "name": "string",
        "job_title": "string",
        "job_type": "string",
        "department": "string",
        "company": "string",
        "company_size": "string",
        "industry": "string",
        "headline": "string",
        "years_experience": 0,
        "profile_url": "https://example.com/..."
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TrustRadius Software Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trustradius/software/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.trustradius.com/products/hubspot-crm/reviews"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
