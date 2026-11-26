# Best Buy Product Details API: Python example

Get product details from a BestBuy.com product URL, including price, ratings, specifications, images and availability.

A working Python example for the DataGuru **Best Buy Product Details API**, a Best Buy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/bestbuy-product-details/
- Documentation: https://dataguru.cc/documentation/bestbuy-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/bestbuy/products/details`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Full Best Buy product URL (e.g. https://www.bestbuy.com/site/hp-14-laptop.../6667483.p?skuId=6667483). |

## Response

Top-level fields: `sku`, `title`, `brand`, `model_number`, `upc`, `url`, `categories`, `price`, `rating`, `qa_stats`, `availability`, `description`, `bullet_descriptions`, `specifications`, `specifications_detailed`, `images`, `variants`, `badges`, `seller`, `return_policy_url`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "sku": "string",
  "title": "string",
  "brand": "string",
  "model_number": "string",
  "upc": "string",
  "url": "https://example.com/...",
  "categories": [
    "string"
  ],
  "price": {
    "current_price": 0.0,
    "regular_price": 0.0,
    "savings": 0.0,
    "savings_percentage": 0.0,
    "currency": "USD",
    "open_box_options": [
      {
        "condition": "string",
        "price": 0.0,
        "pdp_url": "https://example.com/...",
        "availability": "string"
      }
    ]
  },
  "rating": {
    "average_rating": 0.0,
    "review_count": 0,
    "review_summary": "string"
  },
  "qa_stats": {
    "answered_questions": 0
  },
  "availability": {
    "in_stock": false,
    "status": "string"
  },
  "description": "string",
  "bullet_descriptions": [
    "string"
  ],
  "specifications": {},
  "specifications_detailed": [
    {
      "category": "string",
      "name": "string",
      "value": "string",
      "definition": "string"
    }
  ],
  "images": [
    "string"
  ],
  "variants": [
    {
      "bsin": "string",
      "sku": "string",
      "options": [
        {
          "name": "string",
          "value": "string"
        }
      ]
    }
  ],
  "badges": [
    "string"
  ],
  "seller": {
    "name": "Best Buy",
    "type": "1P"
  },
  "return_policy_url": "https://example.com/...",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Best Buy Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/bestbuy/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.bestbuy.com/product/apple-airpods-4-white/JJGCQ83JQ5"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
