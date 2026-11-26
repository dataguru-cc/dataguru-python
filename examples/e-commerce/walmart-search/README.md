# Walmart Search API: Python example

Search Walmart by keyword or search URL and get matching products, seller details, ratings and reviews.

A working Python example for the DataGuru **Walmart Search API**, a Walmart scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/walmart-search/
- Documentation: https://dataguru.cc/documentation/walmart-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/walmart/search`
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
| `location` | string | no | Two-letter country code to localise results (e.g. US). Default: `US`. |
| `page` | integer | no | Page number of search results. Default: `1`. |
| `query` | string | yes | Search keyword or full Walmart search URL (e.g. "air fryer" or "https://www.walmart.com/search?q=air+fryer"). |

## Response

Top-level fields: `title`, `description`, `totalItemCount`, `item`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_results": [
    {
      "title": "string",
      "description": "string",
      "totalItemCount": 0,
      "item": [
        {
          "title": "string",
          "id": "1234567890",
          "usItemId": "1234567890",
          "type": "string",
          "thumbnail": "https://example.com/...",
          "brand": "string",
          "canonicalUrl": "https://example.com/...",
          "returnPolicy": {},
          "rating": {
            "averageRating": 0.0,
            "numberOfReviews": 0
          },
          "fulfillment": {
            "isEligibleForPickup": false,
            "isEligibleForDelivery": false
          },
          "priceInfo": {
            "linePrice": "string",
            "itemPrice": "string",
            "unitPrice": "string"
          },
          "orderLimit": 0,
          "isSponsoredFlag": false,
          "shippingOption": "string"
        }
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Walmart Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/walmart/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "https://www.walmart.com/search?q=air+fryer"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
