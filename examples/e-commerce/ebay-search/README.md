# eBay Search API: Python example

Scrape eBay search results including listings, prices, sellers, filters, categories, and pagination.

A working Python example for the DataGuru **eBay Search API**, a eBay scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/ebay-search/
- Documentation: https://dataguru.cc/documentation/ebay-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/search`
- Price: $0.0013 per successful request ($1.30 per 1,000). New accounts get $1.00 of free credit.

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
| `query` | string | yes | Search query or full eBay search URL (e.g. 'macbook pro' or 'https://www.ebay.com/sch/i.html?_nkw=macbook+pro'). |

## Response

Top-level fields: `search_metadata`, `search_information`, `search_results`, `popular_filters`, `categories`, `related_searches`, `inline_results`, `pagination`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_metadata": {
    "status": "Success",
    "ebay_url": "https://example.com/..."
  },
  "search_information": {
    "total_results": 0,
    "total_results_text": "string",
    "query_displayed": "string"
  },
  "search_results": [
    {
      "position": 0,
      "itemId": "1234567890",
      "title": "string",
      "subtitle": "string",
      "is_new_listing": false,
      "seller": {
        "name": "string",
        "feedback": "string",
        "extracted_feedback": 0,
        "positive_feedback_percent": "string"
      },
      "condition": "string",
      "is_sponsored": false,
      "rating": "string",
      "reviews": "string",
      "reviews_link": "https://example.com/...",
      "buying_format": "string",
      "is_best_offer": false,
      "price": "string",
      "extracted_price": 0.0,
      "extracted_price_max": 0.0,
      "original_price": "string",
      "extracted_original_price": 0.0,
      "discount": "string",
      "link": "https://example.com/...",
      "items_sold": "string",
      "extracted_items_sold": 0,
      "watchers": "string",
      "extracted_watchers": 0,
      "bids": {
        "count": 0,
        "time_left": "string"
      },
      "promotion": "string",
      "stock_status": "string",
      "location": "string",
      "epid": "1234567890",
      "extensions": [
        "string"
      ],
      "shipping": "string",
      "extracted_shipping": 0.0,
      "delivery_days": "string",
      "is_free_return": false,
      "sold_date": "2026-01-01T12:00:00Z",
      "thumbnail": "https://example.com/...",
      "shipping_to": "string",
      "product_api_link": "https://example.com/..."
    }
  ],
  "popular_filters": [
    {
      "name": "string",
      "parameter": "string",
      "link": "https://example.com/..."
    }
  ],
  "categories": [
    {
      "name": "string",
      "id": 0,
      "link": "https://example.com/..."
    }
  ],
  "related_searches": [
    {
      "query": "string",
      "link": "https://example.com/..."
    }
  ],
  "inline_results": [
    {
      "title": "string",
      "items": [
        {
          "title": "string",
          "price": "string",
          "extracted_price": 0.0,
          "link": "https://example.com/..."
        }
      ]
    }
  ],
  "pagination": {
    "current": 0,
    "next": "https://example.com/...",
    "other_pages": {}
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "eBay Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ebay/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "macbook pro"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
