# AliExpress Product Search API: Python example

Search AliExpress by keyword and get matching products with titles, prices, discounts, ratings, units sold, images, and shipping details.

A working Python example for the DataGuru **AliExpress Product Search API**, a AliExpress scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/aliexpress-product-search/
- Documentation: https://dataguru.cc/documentation/aliexpress-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/aliexpress/products/search`
- Price: $0.0018 per successful request ($1.80 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of search results to return (up to 60). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). Prices and currency follow this country. |
| `query` | string | yes | Search keywords, e.g. "bluetooth headphones" |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `related_searches`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "total_results": 0,
  "returned_results": 0,
  "related_searches": [
    "string"
  ],
  "results": [
    {
      "product_id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "price": {
        "current_price": 0.0,
        "formatted_price": "string",
        "discount_percent": 0.0,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 0.0
      },
      "units_sold": "string",
      "image": "string",
      "images": [
        "string"
      ],
      "free_shipping": false,
      "delivery_estimate": "string",
      "attributes": [
        "string"
      ],
      "badges": [
        "string"
      ],
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "AliExpress Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/aliexpress/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bluetooth headphones"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
