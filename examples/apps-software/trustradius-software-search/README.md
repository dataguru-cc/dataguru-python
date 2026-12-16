# TrustRadius Software Search API: Python example

Search TrustRadius by keyword and get matching business software with star scores, rating and review counts, Top Rated categories, primary category and a short description.

A working Python example for the DataGuru **TrustRadius Software Search API**, a TrustRadius scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/trustradius-software-search/
- Documentation: https://dataguru.cc/documentation/trustradius-software-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/trustradius/software/search`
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
| `limit` | integer | no | Maximum number of products to return (1-25). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `page` | integer | no | Results page (25 products per page). Default: `1`. |
| `query` | string | yes | Software keywords or a product name, e.g. "crm" or "project management". |
| `sort` | string | no | Sort order - relevant, reviews (most reviewed), positive (highest rated), critical (lowest rated) or alpha (name). Default: `relevant`. |

## Response

Top-level fields: `query`, `sort`, `page`, `search_url`, `total_results`, `result_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "hubspot",
  "sort": "relevant",
  "page": 1,
  "search_url": "https://www.trustradius.com/search?t=product&q=hubspot",
  "total_results": 304,
  "result_count": 24,
  "results": [
    {
      "position": 1,
      "name": "HubSpot Academy",
      "slug": "hubspot-academy",
      "url": "https://www.trustradius.com/products/hubspot-academy/reviews",
      "logo": "https://media.trustradius.com/product-logos/sN/3J/I810AKO1I1H4-180x180.JPEG",
      "star_rating": 4.5,
      "ratings_count": 112,
      "review_count": 8,
      "has_score": true,
      "customer_verified": false,
      "top_rated_in": [],
      "primary_category": {
        "name": "eLearning Content Providers",
        "url": "https://www.trustradius.com/elearning-content"
      },
      "alternatives_url": "https://www.trustradius.com/products/hubspot-academy/competitors",
      "description": "HubSpot Academy is a free online training for inbound marketing, sales, and customer service professionals. This eLearning platform, that is available"
    },
    {
      "position": 2,
      "name": "HubSpot CRM",
      "slug": "hubspot-crm",
      "url": "https://www.trustradius.com/products/hubspot-crm/reviews",
      "logo": "https://media.trustradius.com/product-logos/kG/MD/54OQMXSHX37V-180x180.PNG",
      "star_rating": 4.5,
      "ratings_count": 5576,
      "review_count": 1780,
      "has_score": true,
      "customer_verified": true,
      "top_rated_in": [
        "Customer Relationship Management (CRM)",
        "Contact Management",
        "Lead Management",
        "Quote to Cash"
      ],
      "primary_category": {
        "name": "Customer Relationship Management (CRM)",
        "url": "https://www.trustradius.com/crm"
      },
      "alternatives_url": "https://www.trustradius.com/products/hubspot-crm/competitors",
      "description": "HubSpot’s CRM enables growth-minded businesses to optimize their relationships with leads and customers. Through harnessing the power of carefully crafted"
    },
    {
      "position": 4,
      "name": "HubSpot Service Hub",
      "slug": "hubspot-service-hub",
      "url": "https://www.trustradius.com/products/hubspot-service-hub/reviews",
      "logo": "https://media.trustradius.com/product-logos/GP/rr/STBNKNXHND81-180x180.PNG",
      "star_rating": 4.0,
      "ratings_count": 60,
      "review_count": 18,
      "has_score": true,
      "customer_verified": false,
      "top_rated_in": [],
      "primary_category": {
        "name": "Help Desk",
        "url": "https://www.trustradius.com/help-desk"
      },
      "alternatives_url": "https://www.trustradius.com/products/hubspot-service-hub/competitors",
      "description": "HubSpot Service Hub aims to bring customer service data and channels together in one place, and helps scale support through automation and self-service … Feedback collection by providing these capabilities within the unified HubSpot environment. Who Should Use Service Hub:Service Hub is desig"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TrustRadius Software Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trustradius/software/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "crm"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
