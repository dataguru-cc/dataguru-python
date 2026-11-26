# Amazon Keyword Search API: Python example

Search Amazon by keyword and get matching products with titles, prices, ratings and review counts.

A working Python example for the DataGuru **Amazon Keyword Search API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-keyword-search/
- Documentation: https://dataguru.cc/documentation/amazon-keyword-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/keyword-search`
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
| `limit` | integer | no | Maximum number of products to return (1-50). Default: `10`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |
| `query` | string | yes | Search keywords, e.g. "wireless mouse". |

## Response

Top-level fields: `query`, `total_results_parsed`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "total_results_parsed": 0,
  "results": [
    {
      "asin": "string",
      "title": "string",
      "url": "https://example.com/...",
      "image": "https://example.com/...",
      "price": "string",
      "rating": "string",
      "reviews_count": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Keyword Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/keyword-search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wireless mouse"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
