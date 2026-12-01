# Product Hunt Product Launch & Details API: Python example

Scrape Product Hunt product launch details, tagline, makers, upvotes, daily rank, pricing, reviews, awards, categories, and similar products.

A working Python example for the DataGuru **Product Hunt Product Launch & Details API**, a Product Hunt scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/producthunt-product/
- Documentation: https://dataguru.cc/documentation/producthunt-product/
- Endpoint: `POST https://api.dataguru.cc/api/v1/producthunt/product`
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
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Product Hunt product slug (e.g. s-space, notion) or full product URL |

## Response

Top-level fields: `product_name`, `tagline`, `description`, `maker_user_profiles`, `launch_date`, `total_upvote_count`, `daily_rank`, `comment_discussions_count`, `external_website_link`, `rating`, `reviews_count`, `followers_count`, `pricing_type`, `pricing_details`, `logo_url`, `screenshot_urls`, `topics`, `categories`, `awards`, `social_links`, `positive_tags`, `negative_tags`, `similar_products`, `featured_reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_launches": {
    "product_name": "string",
    "tagline": "string",
    "description": "string",
    "maker_user_profiles": [
      {
        "name": "string",
        "headline": "string",
        "profile_url": "https://example.com/...",
        "avatar_url": "https://example.com/..."
      }
    ],
    "launch_date": "2026-01-01T12:00:00Z",
    "total_upvote_count": 0,
    "daily_rank": "string",
    "comment_discussions_count": 0,
    "external_website_link": "https://example.com/...",
    "rating": 0.0,
    "reviews_count": 0,
    "followers_count": 0,
    "pricing_type": "string",
    "pricing_details": [
      {}
    ],
    "logo_url": "https://example.com/...",
    "screenshot_urls": [
      "https://example.com/..."
    ],
    "topics": [
      "string"
    ],
    "categories": [
      "string"
    ],
    "awards": [
      "string"
    ],
    "social_links": {
      "twitter": "string",
      "facebook": "string",
      "linkedin": "string",
      "instagram": "string",
      "github": "string"
    },
    "positive_tags": [
      "string"
    ],
    "negative_tags": [
      "string"
    ],
    "similar_products": [
      {}
    ],
    "featured_reviews": [
      {}
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Product Hunt Product Launch & Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/producthunt/product" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "notion"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
