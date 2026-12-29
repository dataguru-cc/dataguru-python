# Shopee Product Search API: Python example

Search Shopee products by keyword across Southeast Asia and global regional markets (Singapore, Malaysia, Philippines, etc.) and get items with titles, prices, ratings, discount rates, seller locations, and high-resolution images.

A working Python example for the DataGuru **Shopee Product Search API**, a Shopee scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/shopee-product-search/
- Documentation: https://dataguru.cc/documentation/shopee-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/shopee/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of search results to return. Default: `20`. |
| `page` | integer | no | Page number for pagination. Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "wireless earbuds" or "mechanical keyboard" |
| `region` | string | no | Two-letter country/region code (SG, MY, PH, ID, VN, TH, TW, BR). Default: `SG`. |

## Response

Top-level fields: `query`, `region`, `domain`, `page`, `page_title`, `total_results`, `returned_results`, `search_url`, `products`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "region": "string",
  "domain": "string",
  "page": 0,
  "page_title": "string",
  "total_results": 0,
  "returned_results": 0,
  "search_url": "https://example.com/...",
  "products": [
    {
      "item_id": "1234567890",
      "shop_id": "1234567890",
      "title": "string",
      "brand": "string",
      "url": "https://example.com/...",
      "price": 0.0,
      "original_price": 0.0,
      "currency": "USD",
      "currency_symbol": "string",
      "discount_percentage": 0,
      "discount_label": "string",
      "rating": 0.0,
      "seller_location": "string",
      "is_local_delivery": false,
      "warranty": "string",
      "image": "string",
      "image_webp": "string",
      "badges": [
        "string"
      ],
      "is_mall": false,
      "is_preferred": false,
      "display_model_id": "1234567890",
      "extra_params": {}
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Shopee Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shopee/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wireless earbuds"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
