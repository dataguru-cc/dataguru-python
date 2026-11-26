# Wayfair Product Details API: Python example

Get product details from a Wayfair.com product URL, including price, ratings, specifications, dimensions, images and availability.

A working Python example for the DataGuru **Wayfair Product Details API**, a Wayfair scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/wayfair-product-details/
- Documentation: https://dataguru.cc/documentation/wayfair-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/wayfair/products/details`
- Price: $0.0032 per successful request ($3.20 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Full Wayfair product URL (e.g. https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html). |

## Response

Top-level fields: `product_id`, `title`, `brand`, `collection`, `url`, `part_number`, `description`, `features`, `price`, `rating`, `availability`, `selected_options`, `images`, `categories`, `dimensions`, `specifications`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "title": "string",
  "brand": "string",
  "collection": "string",
  "url": "https://example.com/...",
  "part_number": "string",
  "description": "string",
  "features": [
    "string"
  ],
  "price": {
    "current_price": 0.0,
    "regular_price": 0.0,
    "discount": "string",
    "currency": "USD"
  },
  "rating": {
    "average_rating": 0.0,
    "review_count": 0
  },
  "availability": {
    "in_stock": false,
    "status": "string",
    "message": "string",
    "delivery": "string",
    "delivery_estimate": "string"
  },
  "selected_options": [
    "string"
  ],
  "images": [
    "string"
  ],
  "categories": [
    "string"
  ],
  "dimensions": {},
  "specifications": {},
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Wayfair Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wayfair/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
