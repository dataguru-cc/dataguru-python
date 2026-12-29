# Lazada Product Details API: Python example

Get product details from a Lazada product URL, including price, discount, ratings, purchase options, specifications, images, seller and delivery information.

A working Python example for the DataGuru **Lazada Product Details API**, a Lazada scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/lazada-product-details/
- Documentation: https://dataguru.cc/documentation/lazada-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/lazada/products/details`
- Price: $0.0059 per successful request ($5.90 per 1,000). New accounts get $1.00 of free credit.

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
  "product_id": "3474455104",
  "sku_id": "125037587415",
  "title": "[New Launch] Xiaomi Smart Band 11 & 10 | 1.72\" AMOLED, 21-Day Battery, 150+ Sports Modes, Heart Rate & Sleep Tracking, 5ATM",
  "url": "https://www.lazada.sg/products/pdp-i3474455104.html",
  "brand": "Xiaomi",
  "price": {
    "current_price": 75.9,
    "original_price": 119,
    "formatted_price": "$75.90",
    "formatted_original_price": null,
    "discount": "36% Off",
    "currency": "SGD"
  },
  "in_stock": true,
  "rating": {
    "average_rating": 4.98,
    "review_count": 190,
    "star_counts": []
  },
  "sold": "748 sold",
  "images": [
    "https://sg-live-01.slatic.net/p/40bdfea48a0b03173c08601e882f0db6.jpg"
  ],
  "options": {},
  "variants": [],
  "highlights": [],
  "description": null,
  "specifications": {},
  "box_contents": null,
  "categories": [],
  "seller": {
    "name": "Xiaomi Official Store",
    "id": "1493712082",
    "url": null,
    "positive_rating": null,
    "highlights": []
  },
  "ships_from": "Singapore",
  "delivery": {
    "option": null,
    "estimate": null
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

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
