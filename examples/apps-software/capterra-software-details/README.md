# Capterra Software Details API: Python example

Get a software product's Capterra profile from its URL, including ratings and rating breakdown, review sentiment, pricing plans, pros and cons, features, integrations, alternatives, support and deployment options, reviewer demographics, FAQs and recent reviews.

A working Python example for the DataGuru **Capterra Software Details API**, a Capterra scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/capterra-software-details/
- Documentation: https://dataguru.cc/documentation/capterra-software-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/capterra/software/details`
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
| `product_url` | string | yes | Full Capterra product URL (e.g. https://www.capterra.com/p/61368/Salesforce/). |

## Response

Top-level fields: `product_id`, `product_uuid`, `name`, `url`, `reviews_url`, `logo`, `description`, `application_category`, `categories`, `rating`, `review_count`, `ratings`, `rating_breakdown`, `review_sentiment`, `pricing`, `used_for`, `shortlist_badges`, `pros`, `cons`, `top_features`, `features`, `integrations_count`, `integrations`, `alternatives`, `support_options`, `training_options`, `deployment_options`, `target_company_sizes`, `reviewer_company_sizes`, `reviewer_industries`, `faqs`, `recent_reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "product_uuid": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "reviews_url": "https://example.com/...",
  "logo": "string",
  "description": "string",
  "application_category": "string",
  "categories": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "rating": 0.0,
  "review_count": 0,
  "ratings": {
    "ease_of_use": 0.0,
    "customer_service": 0.0,
    "features": 0.0,
    "value_for_money": 0.0
  },
  "rating_breakdown": {},
  "review_sentiment": {
    "positive": 0,
    "neutral": 0,
    "negative": 0
  },
  "pricing": {
    "starting_price": 0.0,
    "starting_price_unit": "string",
    "currency": "USD",
    "has_free_trial": false,
    "has_free_version": false,
    "credit_card_required": false,
    "plans": [
      {
        "name": "string",
        "price": 0.0,
        "custom_price": "string",
        "pricing_model": "string",
        "payment_frequency": "string",
        "description": "string",
        "features": [
          "string"
        ]
      }
    ]
  },
  "used_for": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "shortlist_badges": [
    {
      "category": "string",
      "year": "string",
      "url": "https://example.com/..."
    }
  ],
  "pros": [
    {
      "title": "string",
      "summary": "string",
      "sentiment_percent": 0,
      "review_mentions": 0,
      "example_quote": "string",
      "example_reviewer": "string"
    }
  ],
  "cons": [
    {
      "title": "string",
      "summary": "string",
      "sentiment_percent": 0,
      "review_mentions": 0,
      "example_quote": "string",
      "example_reviewer": "string"
    }
  ],
  "top_features": [
    {
      "name": "string",
      "rating": 0.0,
      "review_count": 0,
      "description": "string"
    }
  ],
  "features": [
    "string"
  ],
  "integrations_count": 0,
  "integrations": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "alternatives": [
    {
      "product_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "review_count": 0,
      "starting_price": 0.0,
      "pricing_model": "string",
      "payment_frequency": "string",
      "has_free_trial": false,
      "has_free_version": false
    }
  ],
  "support_options": [
    "string"
  ],
  "training_options": [
    "string"
  ],
  "deployment_options": [
    "string"
  ],
  "target_company_sizes": [
    "string"
  ],
  "reviewer_company_sizes": [
    {
      "name": "string",
      "percent": 0
    }
  ],
  "reviewer_industries": [
    {
      "name": "string",
      "percent": 0
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "recent_reviews": [
    {
      "id": "1234567890",
      "title": "string",
      "rating": 0.0,
      "date": "2026-01-01T12:00:00Z",
      "reviewer_name": "string",
      "reviewer_job_title": "string",
      "reviewer_industry": "string",
      "time_used": "string",
      "comments": "string",
      "pros": "string",
      "cons": "string",
      "ease_of_use": 0.0,
      "features": 0.0,
      "customer_service": 0.0,
      "value_for_money": 0.0,
      "likelihood_to_recommend": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Capterra Software Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/capterra/software/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.capterra.com/p/61368/Salesforce/"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
