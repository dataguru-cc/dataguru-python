# Target Product Search API: Python example

Search Target.com by keyword and get matching products with titles, prices, ratings, review counts, images, and specifications.

A working Python example for the DataGuru **Target Product Search API**, a Target scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/target-product-search/
- Documentation: https://dataguru.cc/documentation/target-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/target/products/search`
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
| `limit` | integer | no | Maximum number of search results to return. Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "airpods" |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `source`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "total_results": 0,
  "returned_results": 0,
  "source": "string",
  "results": [
    {
      "tcin": "string",
      "title": "string",
      "brand": "string",
      "url": "https://example.com/...",
      "price": {
        "formatted_current_price": "string",
        "formatted_comparison_price": "string",
        "current_retail": 0.0,
        "reg_retail": 0.0,
        "price_type": "string",
        "currency": "USD",
        "on_sale": false
      },
      "rating": 0.0,
      "reviews_count": 0,
      "image": "string",
      "badges": [
        "string"
      ],
      "bullet_descriptions": [
        "string"
      ],
      "specifications": {},
      "dpci": "string",
      "upc": "string",
      "fulfillment": "string",
      "in_stock": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Target Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/target/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "airpods"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
