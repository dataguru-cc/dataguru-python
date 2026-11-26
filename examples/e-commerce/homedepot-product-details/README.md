# Home Depot Product Details API: Python example

Get maximum detailed product data from a HomeDepot.com product URL using deep Apollo state and schema parsing.

A working Python example for the DataGuru **Home Depot Product Details API**, a Home Depot scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/homedepot-product-details/
- Documentation: https://dataguru.cc/documentation/homedepot-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/homedepot/products/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Home Depot product URL (e.g. https://www.homedepot.com/p/.../322138483). |

## Response

Top-level fields: `item_id`, `title`, `brand`, `model_number`, `store_sku_number`, `url`, `categories`, `price`, `rating`, `qa_stats`, `availability`, `description`, `highlights`, `bullet_descriptions`, `key_features`, `specifications`, `specifications_detailed`, `images`, `video`, `badges`, `manuals_and_guides`, `collection`, `return_policy`, `product_department`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "item_id": "1234567890",
  "title": "string",
  "brand": "string",
  "model_number": "string",
  "store_sku_number": "string",
  "url": "https://example.com/...",
  "categories": [
    "string"
  ],
  "price": {
    "current_price": 0.0,
    "original_price": 0.0,
    "dollar_off": 0.0,
    "percentage_off": 0.0,
    "savings_center": "string",
    "unit_of_measure": "each",
    "currency": "USD",
    "price_valid_until": "string"
  },
  "rating": {
    "average_rating": 0.0,
    "total_reviews": 0
  },
  "qa_stats": {
    "total_questions": 0
  },
  "availability": {
    "in_stock": false,
    "buyable": false,
    "quantity_limit": 0
  },
  "description": "string",
  "highlights": [
    "string"
  ],
  "bullet_descriptions": [
    "string"
  ],
  "key_features": {},
  "specifications": {},
  "specifications_detailed": [
    {
      "category": "string",
      "name": "string",
      "value": "string"
    }
  ],
  "images": [
    "string"
  ],
  "video": {
    "name": "string",
    "description": "string",
    "thumbnail_url": "https://example.com/...",
    "content_url": "https://example.com/..."
  },
  "badges": [
    {
      "name": "string",
      "label": "string"
    }
  ],
  "manuals_and_guides": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "collection": {
    "name": "string",
    "collection_id": "1234567890",
    "url": "https://example.com/..."
  },
  "return_policy": {
    "returnable": "string",
    "return_days": 0
  },
  "product_department": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Home Depot Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/homedepot/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.homedepot.com/p/DEWALT-20V-MAX-Cordless-1-2-in-Drill-Driver-2-20V-1-3Ah-Batteries-Charger-and-Bag-DCD771C2/204279858"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
