# Flipkart Product Details API: Python example

Get product details from a Flipkart product URL, including price and MRP, ratings with breakdown, specifications, images, seller, delivery and featured reviews.

A working Python example for the DataGuru **Flipkart Product Details API**, a Flipkart scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/flipkart-product-details/
- Documentation: https://dataguru.cc/documentation/flipkart-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/flipkart/products/details`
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
| `product_url` | string | yes | Full Flipkart product URL (e.g. https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK). |

## Response

Top-level fields: `product_id`, `listing_id`, `title`, `brand`, `url`, `category`, `price`, `rating`, `images`, `selected_options`, `specifications`, `availability`, `seller`, `delivery`, `return_policy`, `top_reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "listing_id": "1234567890",
  "title": "string",
  "brand": "string",
  "url": "https://example.com/...",
  "category": "string",
  "price": {
    "current_price": 0.0,
    "original_price": 0.0,
    "discount_percent": 0.0,
    "currency": "USD"
  },
  "rating": {
    "average": 0.0,
    "rating_count": 0,
    "review_count": 0,
    "distribution": {},
    "aspects": {}
  },
  "images": [
    "string"
  ],
  "selected_options": [
    {
      "name": "string",
      "value": "string"
    }
  ],
  "specifications": [
    {
      "section": "string",
      "specs": {}
    }
  ],
  "availability": {
    "in_stock": false,
    "status": "string"
  },
  "seller": {
    "name": "string",
    "rating": 0.0,
    "id": "1234567890"
  },
  "delivery": {
    "min_days": 0,
    "max_days": 0,
    "cash_on_delivery": false
  },
  "return_policy": "string",
  "top_reviews": [
    {
      "title": "string",
      "rating": 0.0,
      "author": "string",
      "date": "2026-01-01T12:00:00Z",
      "text": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Flipkart Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/flipkart/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
