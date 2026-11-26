# Alibaba Product Details API: Python example

Get product details from an Alibaba product URL, including quantity-based prices, minimum order, specifications, purchase options, images and supplier information.

A working Python example for the DataGuru **Alibaba Product Details API**, a Alibaba scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/alibaba-product-details/
- Documentation: https://dataguru.cc/documentation/alibaba-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/alibaba/products/details`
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
| `location` | string | no | Two-letter country code (default US). Prices and currency follow this country. |
| `product_url` | string | yes | Full Alibaba product URL (e.g. https://www.alibaba.com/product-detail/Wireless-Headphones_1601749124707.html). |

## Response

Top-level fields: `product_id`, `title`, `url`, `brand`, `price`, `min_order`, `rating`, `images`, `videos`, `options`, `specifications`, `categories`, `ships_from`, `supplier`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "title": "string",
  "url": "https://example.com/...",
  "brand": "string",
  "price": {
    "min_price": 0.0,
    "max_price": 0.0,
    "formatted_price": "string",
    "currency": "USD",
    "unit": "string",
    "tiers": [
      {
        "min_quantity": 0,
        "max_quantity": 0,
        "price": 0.0,
        "formatted_price": "string"
      }
    ]
  },
  "min_order": "string",
  "rating": {
    "average_rating": 0.0,
    "review_count": 0
  },
  "images": [
    "string"
  ],
  "videos": [
    "string"
  ],
  "options": {},
  "specifications": {},
  "categories": [
    "string"
  ],
  "ships_from": "string",
  "supplier": {
    "name": "string",
    "url": "https://example.com/...",
    "country": "string",
    "business_type": "string",
    "years_on_platform": "string",
    "employees": "string",
    "response_time": "string",
    "on_time_delivery_rate": "string",
    "average_rating": 0.0,
    "review_count": 0
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Alibaba Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/alibaba/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.alibaba.com/product-detail/Us-Warehouse-Direct-Sales-Noise-Cancelling_1602004873313.html"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
