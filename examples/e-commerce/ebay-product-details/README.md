# eBay Product Details API: Python example

Scrape eBay product details, price, condition, seller feedback, specifications, shipping, and return policies.

A working Python example for the DataGuru **eBay Product Details API**, a eBay scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/ebay-product-details/
- Documentation: https://dataguru.cc/documentation/ebay-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/products/details`
- Price: $0.0013 per successful request ($1.30 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [eBay Search](../../e-commerce/ebay-search/) to find a `product_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US). Default: `US`. |
| `product_url` | string | yes | Full eBay Product URL or Item ID (e.g. 168130314813 or https://www.ebay.com/itm/168130314813). |

## Response

Top-level fields: `title`, `itemId`, `product_category`, `seller`, `likes`, `price`, `extracted_price`, `listing_lifecycle`, `condition`, `condition_snippet`, `is_buy_it_now`, `buy_it_now_link`, `availability`, `main_image`, `images`, `shipping_details`, `return_details`, `payment_methods`, `extensions`, `specifications`, `upc`, `item_description_from_seller`, `product`, `about_seller`, `sections`, `sold_out`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_results": {
    "title": "string",
    "itemId": "1234567890",
    "product_category": [
      {
        "name": "string",
        "link": "https://example.com/..."
      }
    ],
    "seller": {
      "name": "string",
      "reviews": "string",
      "positive_feedback_percent": "string",
      "thumbnail": "https://example.com/..."
    },
    "likes": 0,
    "price": "string",
    "extracted_price": 0.0,
    "listing_lifecycle": "string",
    "condition": "string",
    "condition_snippet": "string",
    "is_buy_it_now": false,
    "buy_it_now_link": "https://example.com/...",
    "availability": "string",
    "main_image": "https://example.com/...",
    "images": [
      "https://example.com/..."
    ],
    "shipping_details": [
      {
        "shipping_service": "string",
        "shipping_cost": "string",
        "estimated_delivery": "string"
      }
    ],
    "return_details": {
      "returns_accepted": false,
      "return_period": "string",
      "return_shipping_paid_by": "string"
    },
    "payment_methods": [
      "string"
    ],
    "extensions": [
      "string"
    ],
    "specifications": [
      {
        "name": "string",
        "value": "string"
      }
    ],
    "upc": "string",
    "item_description_from_seller": "string",
    "product": {
      "product_id": "1234567890",
      "rating": 0.0,
      "feature_rating": {},
      "reviews": 0,
      "reviews_histogram": {}
    },
    "about_seller": {
      "name": "string",
      "bio": "string",
      "positive_feedback_percent": 0.0,
      "items_sold": 0,
      "joined": "string",
      "link": "https://example.com/...",
      "contact": "string",
      "feature_rating": {},
      "popular_categories": [
        {
          "name": "string",
          "link": "https://example.com/..."
        }
      ],
      "reviews": {
        "all_products": {
          "total": 0,
          "reviews": [
            "string"
          ]
        }
      }
    },
    "sections": [
      "string"
    ],
    "sold_out": false
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "eBay Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ebay/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
