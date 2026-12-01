# Capterra Software Search API: Python example

Search Capterra by keyword or category URL and get the ranked software in the best matching category with ratings, review counts, rating breakdowns, vendors, descriptions, pricing and free trial flags, and related categories.

A working Python example for the DataGuru **Capterra Software Search API**, a Capterra scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/capterra-software-search/
- Documentation: https://dataguru.cc/documentation/capterra-software-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/capterra/software/search`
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
| `limit` | integer | no | Maximum number of products to return (1-25). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `page` | integer | no | Category results page (25 products per page). Default: `1`. |
| `query` | string | yes | Software keywords, e.g. "crm" or "project management", or a Capterra category URL (e.g. https://www.capterra.com/project-management-software/). |

## Response

Top-level fields: `query`, `source`, `category`, `related_categories`, `result_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "source": "category",
  "category": {
    "name": "string",
    "url": "https://example.com/...",
    "total_products": 0,
    "page": 0
  },
  "related_categories": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "result_count": 0,
  "results": [
    {
      "position": 0,
      "product_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "reviews_url": "https://example.com/...",
      "vendor": "string",
      "logo": "string",
      "short_description": "string",
      "description": "string",
      "rating": 0.0,
      "review_count": 0,
      "ratings": {
        "ease_of_use": 0.0,
        "customer_service": 0.0,
        "features": 0.0,
        "value_for_money": 0.0
      },
      "rating_breakdown": {},
      "recommend_percent": 0,
      "has_free_trial": false,
      "has_free_version": false,
      "starting_price": 0.0,
      "integrations_count": 0,
      "top_features": [
        "string"
      ],
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Capterra Software Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/capterra/software/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "https://www.capterra.com/project-management-software/"}'
```

## Related APIs

- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
