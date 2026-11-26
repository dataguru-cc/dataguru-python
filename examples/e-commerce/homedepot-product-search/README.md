# Home Depot Product Search API: Python example

Search HomeDepot.com by keyword and get matching products with prices, ratings, review counts, images, inventory, and badges.

A working Python example for the DataGuru **Home Depot Product Search API**, a Home Depot scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/homedepot-product-search/
- Documentation: https://dataguru.cc/documentation/homedepot-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/homedepot/products/search`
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
| `query` | string | yes | Search keywords, e.g. "dewalt drill" |

## Response

Top-level fields: `query`, `total_results`, `total_found`, `returned_results`, `returned_count`, `bread_crumbs`, `related_searches`, `visual_navigation`, `products`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "total_results": 0,
  "total_found": 0,
  "returned_results": 0,
  "returned_count": 0,
  "bread_crumbs": [
    "string"
  ],
  "related_searches": [
    "string"
  ],
  "visual_navigation": [
    {
      "label": "string",
      "url": "https://example.com/...",
      "category_id": "1234567890"
    }
  ],
  "products": [
    {
      "item_id": "1234567890",
      "title": "string",
      "brand": "string",
      "model_number": "string",
      "store_sku_number": "string",
      "url": "https://example.com/...",
      "price": {
        "current_price": 0.0,
        "original_price": 0.0,
        "dollar_off": 0.0,
        "percentage_off": 0.0,
        "savings_center": "string",
        "unit_of_measure": "each",
        "currency": "USD"
      },
      "rating": {
        "average_rating": 0.0,
        "total_reviews": 0
      },
      "primary_image": "string",
      "images": [
        "string"
      ],
      "badges": [
        {
          "name": "string",
          "label": "string"
        }
      ],
      "categories": [
        "string"
      ],
      "fulfillment": {
        "in_stock": false,
        "free_shipping": false,
        "pickup_available": false,
        "delivery_available": false,
        "store_quantity": 0,
        "online_quantity": 0
      },
      "collection": {
        "name": "string",
        "collection_id": "1234567890",
        "url": "https://example.com/..."
      },
      "returnable": "string",
      "product_department": "string",
      "product_type": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Home Depot Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/homedepot/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "dewalt drill"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
