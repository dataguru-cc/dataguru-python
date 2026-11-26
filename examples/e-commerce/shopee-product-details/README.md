# Shopee Product Details API: Python example

Get maximum detailed product data from a Shopee product URL including full specifications, pricing, ratings, high-res images, seller location, promotional badges, and parsed features.

A working Python example for the DataGuru **Shopee Product Details API**, a Shopee scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/shopee-product-details/
- Documentation: https://dataguru.cc/documentation/shopee-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/shopee/products/details`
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
| `product_url` | string | yes | Full Shopee product URL (e.g. https://shopee.sg/product-name-i.12345678.9876543210). |
| `region` | string | no | Two-letter country/region code (default SG). |

## Response

Top-level fields: `item_id`, `shop_id`, `product_url`, `title`, `brand`, `model`, `description`, `highlights`, `pricing`, `rating`, `seller`, `shipping`, `availability`, `warranty`, `specifications`, `features`, `image`, `images`, `badges`, `region`, `domain`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "item_id": "1234567890",
  "shop_id": "1234567890",
  "product_url": "https://example.com/...",
  "title": "string",
  "brand": "string",
  "model": "string",
  "description": "string",
  "highlights": [
    "string"
  ],
  "pricing": {
    "price": 0.0,
    "original_price": 0.0,
    "currency": "USD",
    "currency_symbol": "string",
    "discount_percentage": 0,
    "discount_label": "string"
  },
  "rating": {
    "average_rating": 0.0
  },
  "seller": {
    "shop_id": "1234567890",
    "location": "string",
    "shop_url": "https://example.com/..."
  },
  "shipping": {
    "ships_from": "string",
    "is_local_delivery": false,
    "is_free_shipping": false
  },
  "availability": {
    "is_in_stock": false,
    "status": "string"
  },
  "warranty": "string",
  "specifications": {},
  "features": [
    {
      "feature": "string",
      "benefit": "string"
    }
  ],
  "image": "string",
  "images": [
    "string"
  ],
  "badges": [
    "string"
  ],
  "region": "string",
  "domain": "string",
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Shopee Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shopee/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://shopee.sg/🔥ready-stock🔥-Wireless-Mouse-2.4Ghz-Receiver-Optical-Adjustable-Silent-led-usb-Rechargeable-for-Laptop-notebook-鼠标-i.520130789.12815045869"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
