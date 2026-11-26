# Lazada Product Details API: Python example

Get product details from a Lazada product URL, including price, discount, ratings, purchase options, specifications, images, seller and delivery information.

A working Python example for the DataGuru **Lazada Product Details API**, a Lazada scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/lazada-product-details/
- Documentation: https://dataguru.cc/documentation/lazada-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/lazada/products/details`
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
| `product_url` | string | yes | Full Lazada product URL from any Lazada country site (e.g. https://www.lazada.sg/products/pdp-i3325102351.html). |

## Response

Top-level fields: `product_id`, `sku_id`, `title`, `url`, `brand`, `price`, `in_stock`, `rating`, `sold`, `images`, `options`, `variants`, `highlights`, `description`, `specifications`, `box_contents`, `categories`, `seller`, `ships_from`, `delivery`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "sku_id": "1234567890",
  "title": "string",
  "url": "https://example.com/...",
  "brand": "string",
  "price": {
    "current_price": 0.0,
    "original_price": 0.0,
    "formatted_price": "string",
    "formatted_original_price": "string",
    "discount": "string",
    "currency": "USD"
  },
  "in_stock": false,
  "rating": {
    "average_rating": 0.0,
    "review_count": 0,
    "star_counts": [
      0
    ]
  },
  "sold": "string",
  "images": [
    "string"
  ],
  "options": {},
  "variants": [
    {
      "sku_id": "1234567890",
      "options": {},
      "price": {
        "current_price": 0.0,
        "original_price": 0.0,
        "formatted_price": "string",
        "formatted_original_price": "string",
        "discount": "string",
        "currency": "USD"
      },
      "image": "string",
      "in_stock": false,
      "url": "https://example.com/..."
    }
  ],
  "highlights": [
    "string"
  ],
  "description": "string",
  "specifications": {},
  "box_contents": "string",
  "categories": [
    "string"
  ],
  "seller": {
    "name": "string",
    "id": "1234567890",
    "url": "https://example.com/...",
    "positive_rating": "string",
    "highlights": [
      "string"
    ]
  },
  "ships_from": "string",
  "delivery": {
    "option": "string",
    "estimate": "string"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Lazada Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/lazada/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.lazada.sg/products/pdp-i3302822313.html"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
