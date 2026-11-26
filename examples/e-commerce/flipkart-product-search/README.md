# Flipkart Product Search API: Python example

Search Flipkart (India) by keyword and get matching products with titles, prices in INR, discounts, ratings, key specifications, images and badges.

A working Python example for the DataGuru **Flipkart Product Search API**, a Flipkart scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/flipkart-product-search/
- Documentation: https://dataguru.cc/documentation/flipkart-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/flipkart/products/search`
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
| `limit` | integer | no | Maximum number of search results to return (up to 40). Default: `24`. |
| `query` | string | yes | Search keywords, e.g. "iphone" |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "product_id": "1234567890",
      "listing_id": "1234567890",
      "title": "string",
      "subtitle": "string",
      "brand": "string",
      "url": "https://example.com/...",
      "price": {
        "current_price": 0.0,
        "original_price": 0.0,
        "discount_percent": 0.0,
        "currency": "USD"
      },
      "rating": 0.0,
      "rating_count": 0,
      "review_count": 0,
      "image": "string",
      "key_specs": [
        "string"
      ],
      "category": "string",
      "in_stock": false,
      "flipkart_assured": false,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Flipkart Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/flipkart/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "iphone"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
