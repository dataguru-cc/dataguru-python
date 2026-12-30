# Taobao Product Search API: Python example

Search Taobao and Tmall by keyword or catalogue search URL and get the first 20 products with full titles, prices, ratings, shop names, images, and catalogue URLs. Chinese keywords give the best coverage; a keyword without a page in the public catalogue returns an empty list.

A working Python example for the DataGuru **Taobao Product Search API**, a Taobao scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/taobao-product-search/
- Documentation: https://dataguru.cc/documentation/taobao-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/products/search`
- Price: $0.0007 per successful request ($0.70 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Number of products to return (1-20). Default: `20`. |
| `location` | string | no | Country catalogue to search. It sets the currency of the local price. Default: `SG`. |
| `query` | string | yes | Search keywords, or a Taobao catalogue search URL such as https://sg.world.taobao.com/product/esp32.htm. |

## Response

Top-level fields: `query`, `location`, `search_url`, `page`, `page_size`, `total_results`, `returned_results`, `breadcrumbs`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "location": "string",
  "search_url": "https://example.com/...",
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
      "local_price": 0.0,
      "local_currency": "string",
      "local_price_text": "string",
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
    "endpoint": "Taobao Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/taobao/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "蓝牙耳机", "limit": 10}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
