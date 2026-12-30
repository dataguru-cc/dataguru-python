# Taobao Product Details API: Python example

Get Taobao or Tmall product details from a catalogue item URL or item key, including price, main image, shop scores, location, breadcrumbs, and a sample review. The site often shortens the title here; the search and listing endpoints return it in full.

A working Python example for the DataGuru **Taobao Product Details API**, a Taobao scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/taobao-product-details/
- Documentation: https://dataguru.cc/documentation/taobao-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/products/details`
- Price: $0.0005 per successful request ($0.50 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Taobao Product Search](../../e-commerce/taobao-product-search/) to find a `product_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Catalogue item URL or item key from the search or listing endpoints (e.g. https://www.taobao.com/list/item/azNURlI0Q1BlYlJxNFNxQW9RS1ZZQT09.htm). Numeric item ids are not supported. |

## Response

Top-level fields: `product_id`, `item_key`, `title`, `title_truncated`, `url`, `taobao_url`, `platform`, `price`, `original_price`, `currency`, `price_note`, `location`, `category_id`, `root_category_id`, `free_shipping`, `description`, `main_image`, `images`, `breadcrumbs`, `seller`, `payment_methods`, `review_sample`, `reviews_have_more`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "item_key": "string",
  "title": "string",
  "title_truncated": false,
  "url": "https://example.com/...",
  "taobao_url": "https://example.com/...",
  "platform": "string",
  "price": 0.0,
  "original_price": 0.0,
  "currency": "USD",
  "price_note": "string",
  "location": "string",
  "category_id": "1234567890",
  "root_category_id": "1234567890",
  "free_shipping": false,
  "description": "string",
  "main_image": "string",
  "images": [
    "string"
  ],
  "breadcrumbs": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "seller": {
    "shop_id": "1234567890",
    "shop_name": "string",
    "shop_url": "https://example.com/...",
    "shop_icon": "string",
    "seller_type": "string",
    "credit_level": "string",
    "item_count": 0,
    "user_id": "1234567890",
    "scores": [
      {
        "name": "string",
        "score": 0.0
      }
    ]
  },
  "payment_methods": [
    "string"
  ],
  "review_sample": [
    {
      "rating": 0.0,
      "content": "string",
      "date": "2026-01-01T12:00:00Z",
      "variant": "string",
      "user": "string",
      "images": [
        "string"
      ],
      "videos": [
        {
          "url": "https://example.com/...",
          "cover": "string"
        }
      ]
    }
  ],
  "reviews_have_more": false,
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Taobao Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/taobao/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
