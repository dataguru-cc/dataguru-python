# Target Product Details API: Python example

Get product details from a Target.com product URL, including price, ratings, specifications, images and availability.

A working Python example for the DataGuru **Target Product Details API**, a Target scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/target-product-details/
- Documentation: https://dataguru.cc/documentation/target-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/target/products/details`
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
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Target product URL (e.g. https://www.target.com/p/.../-/A-93606140). |

## Response

Top-level fields: `tcin`, `dpci`, `upc`, `title`, `brand`, `url`, `breadcrumbs`, `category`, `price`, `rating`, `reviews`, `badges`, `description`, `specifications`, `wellness_attributes`, `images`, `videos`, `variants`, `protection_plans`, `promotions`, `shipping_and_returns`, `availability`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "tcin": "string",
  "dpci": "string",
  "upc": "string",
  "title": "string",
  "brand": {
    "name": "string",
    "id": "1234567890",
    "canonical_url": "https://example.com/..."
  },
  "url": "https://example.com/...",
  "breadcrumbs": [
    "string"
  ],
  "category": {
    "parent_category_id": "1234567890",
    "name": "string",
    "breadcrumbs": [
      {
        "canonical_url": "https://example.com/...",
        "category_id": "1234567890",
        "name": "string"
      }
    ]
  },
  "price": {
    "formatted_current_price": "string",
    "formatted_comparison_price": "string",
    "current_retail_min": 0.0,
    "current_retail_max": 0.0,
    "reg_retail": 0.0,
    "price_type": "string",
    "currency": "USD",
    "on_sale": false
  },
  "rating": {
    "average": 0.0,
    "count": 0,
    "distribution": {},
    "secondary_averages": [
      {}
    ]
  },
  "reviews": {
    "review_count": 0,
    "recommended_count": 0,
    "not_recommended_count": 0,
    "recommended_percentage": 0,
    "guest_reviews_summary": "string",
    "pros": [
      "string"
    ],
    "cons": [
      "string"
    ],
    "overall_sentiment": "string"
  },
  "badges": [
    "string"
  ],
  "description": {
    "headline": "string",
    "bullet_descriptions": [
      "string"
    ],
    "soft_bullets": [
      "string"
    ],
    "downstream_description": "string",
    "downstream_description_html": "string"
  },
  "specifications": {},
  "wellness_attributes": [
    {
      "name": "string",
      "description": "string",
      "badge_url": "https://example.com/..."
    }
  ],
  "images": {
    "primary_image": "string",
    "alternate_images": [
      "string"
    ],
    "all_images": [
      "string"
    ]
  },
  "videos": [
    {
      "video_title": "string",
      "video_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/...",
      "duration": "string",
      "mime_type": "string",
      "captions": [
        "string"
      ]
    }
  ],
  "variants": {
    "children_count": 0,
    "children": [
      {
        "tcin": "string",
        "title": "string",
        "dpci": "string",
        "upc": "string",
        "variation_name": "string",
        "variation_value": "string",
        "formatted_price": "string",
        "current_retail": 0.0,
        "reg_retail": 0.0,
        "primary_image": "string",
        "buy_url": "https://example.com/..."
      }
    ],
    "variation_hierarchy": [
      "string"
    ]
  },
  "protection_plans": [
    {
      "tcin": "string",
      "title": "string",
      "price": "string",
      "bullets": [
        "string"
      ]
    }
  ],
  "promotions": [
    {
      "promotion_id": "1234567890",
      "description": "string",
      "promotion_class": "string",
      "channel": "string",
      "circle_offer": false
    }
  ],
  "shipping_and_returns": {
    "return_policy_message": "string",
    "return_policy_url": "https://example.com/...",
    "cart_add_on_threshold": 0.0,
    "handling": {}
  },
  "availability": {
    "in_stock": false,
    "is_limited_time_offer": false,
    "fast_selling": false
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Target Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/target/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.target.com/p/apple-airpods-5-wireless-earbuds-with-active-noise-cancellation-and-wireless-charging-case/-/A-85978619"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
