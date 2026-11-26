# 1688 Product Details API: Python example

Get maximum detailed wholesale product data from a 1688.com offer URL including tiered wholesale price ladders, MOQ, full specifications, SKU variation matrix, supplier profile, and high-res media gallery.

A working Python example for the DataGuru **1688 Product Details API**, a 1688 scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/1688-product-details/
- Documentation: https://dataguru.cc/documentation/1688-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/1688/products/details`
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
| `location` | string | no | Two-letter country code for proxy routing (default CN). |
| `product_url` | string | yes | Full 1688 offer URL (e.g. https://detail.1688.com/offer/896192389922.html). |

## Response

Top-level fields: `offer_id`, `title`, `url`, `category`, `pricing`, `trade_info`, `seller`, `specifications`, `specifications_detailed`, `sku_props`, `skus`, `images`, `video`, `services`, `package_info`, `detail_url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "offer_id": "1234567890",
  "title": "string",
  "url": "https://example.com/...",
  "category": {
    "id": 0,
    "name": "string"
  },
  "pricing": {
    "display_price": "string",
    "min_price": 0.0,
    "max_price": 0.0,
    "currency": "CNY",
    "unit": "string",
    "price_ladder": [
      {
        "begin_amount": 0,
        "price": 0.0
      }
    ]
  },
  "trade_info": {
    "min_order_quantity": 0,
    "total_inventory": 0,
    "total_sold": 0
  },
  "seller": {
    "company_name": "string",
    "login_id": "1234567890",
    "user_id": 0,
    "member_id": "1234567890",
    "shop_url": "https://example.com/...",
    "service_score": "string",
    "repeat_purchase_rate": "string"
  },
  "specifications": {},
  "specifications_detailed": [
    {
      "fid": 0,
      "name": "string",
      "value": "string",
      "values": [
        "string"
      ]
    }
  ],
  "sku_props": [
    {
      "property_name": "string",
      "options": [
        {
          "name": "string",
          "image_url": "https://example.com/..."
        }
      ]
    }
  ],
  "skus": [
    {
      "sku_id": "1234567890",
      "spec_id": "1234567890",
      "name": "string",
      "price": 0.0,
      "stock": 0,
      "sale_count": 0
    }
  ],
  "images": [
    "string"
  ],
  "video": {},
  "services": [
    {
      "name": "string",
      "description": "string",
      "link": "https://example.com/..."
    }
  ],
  "package_info": {},
  "detail_url": "https://example.com/...",
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "1688 Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/1688/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://detail.1688.com/offer/940552377308.html"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
