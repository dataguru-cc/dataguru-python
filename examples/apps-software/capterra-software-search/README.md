# Capterra Software Search API: Python example

Search Capterra by keyword or category URL and get the ranked software in the best matching category with ratings, review counts, rating breakdowns, vendors, descriptions, pricing and free trial flags, and related categories.

A working Python example for the DataGuru **Capterra Software Search API**, a Capterra scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/capterra-software-search/
- Documentation: https://dataguru.cc/documentation/capterra-software-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/capterra/software/search`
- Price: $0.0054 per successful request ($5.40 per 1,000). New accounts get $1.00 of free credit.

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
  "query": "crm",
  "source": "category",
  "category": {
    "name": "CRM Software",
    "url": "https://www.capterra.com/customer-relationship-management-software/",
    "total_products": 2080,
    "page": 1
  },
  "related_categories": [
    {
      "name": "CRM",
      "url": "https://www.capterra.com/customer-relationship-management-software/"
    },
    {
      "name": "Mac CRM",
      "url": "https://www.capterra.com/mac-crm-software/"
    },
    {
      "name": "Online CRM",
      "url": "https://www.capterra.com/online-crm-software/"
    }
  ],
  "result_count": 25,
  "results": [
    {
      "position": 2,
      "product_id": "245800",
      "name": "monday CRM",
      "url": "https://www.capterra.com/p/245800/Monday-CRM/",
      "reviews_url": "https://www.capterra.com/p/245800/Monday-CRM/reviews/",
      "vendor": "monday.com",
      "logo": "https://gdm-catalog-fmapi-prod.imgix.net/ProductLogo/89099d96-d149-4414-ae0d-25607ca4cd8a.png",
      "short_description": "monday CRM enables revenue teams to improve efficiency at every stage of the customer journey.",
      "description": "monday CRM enables revenue teams to improve efficiency at every stage of the customer journey. The intuitive interface combined with automations and AI, allows revenue leaders to adapt the CRM to their own sales process while cutting costs and saving time. With all customer information centralized in one place, powerful integrations, and custom dashboards and permissions, revenue leaders can…",
      "rating": 4.7,
      "review_count": 468,
      "ratings": {
        "ease_of_use": 4.7,
        "customer_service": null,
        "features": 4.5,
        "value_for_money": 4.5
      },
      "rating_breakdown": {
        "1": 0,
        "2": 5,
        "3": 8,
        "4": 116,
        "5": 339
      },
      "recommend_percent": 85,
      "has_free_trial": true,
      "has_free_version": false,
      "starting_price": 12.0,
      "integrations_count": 23,
      "top_features": [],
      "sponsored": true
    },
    {
      "position": 4,
      "product_id": "116272",
      "name": "Daylite",
      "url": "https://www.capterra.com/p/116272/Daylite-for-Mac/",
      "reviews_url": "https://www.capterra.com/p/116272/Daylite-for-Mac/reviews/",
      "vendor": "Marketcircle",
      "logo": "https://gdm-catalog-fmapi-prod.imgix.net/ProductLogo/ca07dfe8-c3e9-49db-8ee8-c8a73118c04b.png",
      "short_description": "Daylite helps service-based businesses manage clients, projects, and new client opportunities in one app — driving their growth.",
      "description": "Daylite is the all-in-one app built for service-based businesses to manage the entire client cycle in one place. From first meeting to repeat business, Daylite connects every step of the journey, eliminating wasted time and missed details from disconnected tools. It combines CRM, project management, calendars, tasks, notes, and email into one system designed for Apple users. Capture and track…",
      "rating": 4.6,
      "review_count": 362,
      "ratings": {
        "ease_of_use": 4.4,
        "customer_service": 4.6,
        "features": 4.5,
        "value_for_money": 4.4
      },
      "rating_breakdown": {
        "1": 2,
        "2": 6,
        "3": 20,
        "4": 85,
        "5": 249
      },
      "recommend_percent": 83,
      "has_free_trial": false,
      "has_free_version": false,
      "starting_price": null,
      "integrations_count": null,
      "top_features": [],
      "sponsored": true
    },
    {
      "position": 14,
      "product_id": "162588",
      "name": "HoneyBook",
      "url": "https://www.capterra.com/p/162588/HoneyBook/",
      "reviews_url": "https://www.capterra.com/p/162588/HoneyBook/reviews/",
      "vendor": "HoneyBook",
      "logo": "https://gdm-catalog-fmapi-prod.imgix.net/ProductLogo/8c70159d-32c2-43c6-87a7-f1f66d5d622b.png",
      "short_description": "Every CRM tool you need to manage clients, proposals, contracts, invoices, payments, and more. Start your 7 day free trial today.",
      "description": "The go-to CRM for independent professionals—that's HoneyBook. HoneyBook makes it easy to book more clients, manage projects, and get paid all in one place. With proposals, invoices, contracts, payments, and scheduling at your fingertips, you have everything you need to give clients a great experience. Start your 7 day free trial today.",
      "rating": 4.7,
      "review_count": 695,
      "ratings": {
        "ease_of_use": 4.6,
        "customer_service": null,
        "features": 4.5,
        "value_for_money": 4.6
      },
      "rating_breakdown": {
        "1": 10,
        "2": 9,
        "3": 25,
        "4": 77,
        "5": 574
      },
      "recommend_percent": 87,
      "has_free_trial": true,
      "has_free_version": false,
      "starting_price": 36.0,
      "integrations_count": 75,
      "top_features": [],
      "sponsored": true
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
