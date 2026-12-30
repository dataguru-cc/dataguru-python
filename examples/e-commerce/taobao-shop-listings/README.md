# Taobao Shop Listings API: Python example

Get a Taobao or Tmall shop profile and its catalogue products from a shop id or shop URL, including shop scores, titles, prices, and item URLs.

A working Python example for the DataGuru **Taobao Shop Listings API**, a Taobao scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/taobao-shop-listings/
- Documentation: https://dataguru.cc/documentation/taobao-shop-listings/
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/shops/listings`
- Price: $0.0005 per successful request ($0.50 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Number of products to return (1-60). Default: `20`. |
| `shop` | string | yes | Numeric shop id or catalogue shop URL such as https://www.taobao.com/list/dianpu/235362957.htm. |

## Response

Top-level fields: `shop_id`, `shop_name`, `shop_url`, `shop_icon`, `seller_id`, `scores`, `page`, `page_size`, `total_results`, `returned_results`, `breadcrumbs`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "shop_id": "1234567890",
  "shop_name": "string",
  "shop_url": "https://example.com/...",
  "shop_icon": "string",
  "seller_id": "1234567890",
  "scores": [
    {
      "name": "string",
      "score": 0.0
    }
  ],
  "page": 0,
  "page_size": 0,
  "total_results": 0,
  "returned_results": 0,
  "breadcrumbs": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "results": [
    {
      "position": 0,
      "product_id": "1234567890",
      "item_key": "string",
      "title": "string",
      "url": "https://example.com/...",
      "taobao_url": "https://example.com/...",
      "image": "string",
      "price": 0.0,
      "currency": "USD",
      "shop_name": "string",
      "shop_id": "1234567890",
      "shop_url": "https://example.com/...",
      "rating": 0.0,
      "free_shipping": false,
      "category_id": "1234567890",
      "tags": [
        "string"
      ]
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Taobao Shop Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/taobao/shops/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "235362957", "limit": 10}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
