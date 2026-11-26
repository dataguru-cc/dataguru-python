# Walmart Product Details API: Python example

Scrape Walmart product details, pricing, stock, local store pickup, aisle location, and seller info.

A working Python example for the DataGuru **Walmart Product Details API**, a Walmart scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/walmart-products-details/
- Documentation: https://dataguru.cc/documentation/walmart-products-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/walmart/products/details`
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
| `product_url` | string | yes | Provide the full Walmart Product URL to scrape. |
| `zip_code` | string | no | US ZIP code to check local pickup availability and aisle location (e.g. 75001). |

## Response

Top-level fields: `search_information`, `product_results`, `reviews_results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_information": {
    "location": {
      "postal_code": "string",
      "province_code": "string",
      "city": "string"
    }
  },
  "product_results": {
    "us_item_id": "1234567890",
    "product_id": "1234567890",
    "variants": [
      "string"
    ],
    "upc": "string",
    "title": "string",
    "short_description": "string",
    "description": "string",
    "seller_id": "1234567890",
    "seller_name": "string",
    "has_seller_badge": false,
    "brand": "string",
    "standard_delivery_date": "2026-01-01T12:00:00Z",
    "fulfillment_type": "string",
    "in_stock": false,
    "out_of_stock": false,
    "price": 0.0,
    "currency": "USD",
    "was_price": 0.0,
    "fulfillment_badge": "string",
    "fulfillment_title": "string",
    "images": [
      "https://example.com/..."
    ],
    "specifications": [
      {
        "name": "string",
        "value": "string"
      }
    ],
    "variant_categories": [
      "string"
    ],
    "selections": [
      "string"
    ]
  },
  "reviews_results": {
    "ratings": [
      {
        "stars": 0,
        "count": 0,
        "percentage": 0.0
      }
    ],
    "reviews": {
      "rating": 0.0,
      "count": 0,
      "recommended_percentage": 0,
      "top_positive": {},
      "top_negative": {},
      "top_mentions": [
        "string"
      ],
      "customer_reviews": [
        "string"
      ]
    }
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Walmart Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/walmart/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.walmart.com/ip/New-Gourmia-1700W-6-Slice-Digital-Toaster-Oven-Air-Fryer-With-19-One-Touch-Presets-Stainless-Steel/1438286796?classType=VARIANT&athbdg=L1102"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
