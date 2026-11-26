# Amazon Best Sellers API: Python example

Get the current Amazon Best Sellers ranking for a category, with rank, title, price and rating.

A working Python example for the DataGuru **Amazon Best Sellers API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-bestsellers/
- Documentation: https://dataguru.cc/documentation/amazon-bestsellers/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/bestsellers`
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
| `category` | string | yes | Amazon Best Sellers category slug as it appears in the URL, e.g. electronics, books, toys-and-games. |
| `limit` | integer | no | Maximum number of ranked products to return (1-50). Default: `10`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |

## Response

Top-level fields: `bestseller_type`, `category_id`, `category`, `title`, `results`, `pagination`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "bestseller_type": "bestsellers",
  "category_id": "1234567890",
  "category": "string",
  "title": "string",
  "results": [
    {
      "type": "string",
      "rank": 0,
      "title": "string",
      "asin": "string",
      "url": "https://example.com/...",
      "image": "https://example.com/...",
      "stars": 0.0,
      "total_reviews": 0,
      "price": "string",
      "extracted_price": 0.0,
      "position": 0
    }
  ],
  "pagination": {
    "current_page": 0,
    "total_pages": 0
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Best Sellers",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/bestsellers" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "electronics"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
