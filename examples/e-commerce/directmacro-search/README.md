# DirectMacro Search API: Python example

Search DirectMacro by keyword, part number, search URL, or category URL and get matching IT hardware listings with SKU, price, and product URL.

A working Python example for the DataGuru **DirectMacro Search API**, a Direct Macro scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/directmacro-search/
- Documentation: https://dataguru.cc/documentation/directmacro-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/directmacro/search`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of listings to return (1-45). Default: `10`. |
| `page` | integer | no | Page number of search results. A page holds 5, 10, 15, 20, 25 or 45 products, the smallest size that fits `limit`; use one of these as `limit` when paging. Default: `1`. |
| `query` | string | yes | Search keyword, manufacturer part number, or a DirectMacro search/category URL. |

## Response

Top-level fields: `query`, `search_url`, `page`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "search_url": "https://example.com/...",
  "page": 0,
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "position": 0,
      "product_id": "1234567890",
      "sku": "string",
      "mpn": "string",
      "title": "string",
      "url": "https://example.com/...",
      "image": "string",
      "price": 0.0,
      "price_text": "string",
      "currency": "USD"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "DirectMacro Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/directmacro/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "ssd"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
