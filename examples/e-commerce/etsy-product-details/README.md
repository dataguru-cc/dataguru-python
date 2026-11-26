# Etsy Product Details API: Python example

Get listing details from an Etsy product URL, including price and discount, stock, variations, ratings and reviews, shipping, materials, images, description and shop information.

A working Python example for the DataGuru **Etsy Product Details API**, a Etsy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/etsy-product-details/
- Documentation: https://dataguru.cc/documentation/etsy-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/etsy/products/details`
- Price: $0.0032 per successful request ($3.20 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Two-letter country code (default US). Prices and shipping are shown for that country. |
| `product_url` | string | yes | Full Etsy listing URL (e.g. https://www.etsy.com/listing/1016735270/leather-duffel-weekender-bag-men). |

## Response

Top-level fields: `listing_id`, `title`, `url`, `location`, `description`, `price`, `availability`, `quantity_available`, `rating`, `review_count`, `category`, `breadcrumbs`, `materials`, `images`, `variations`, `shipping`, `shop`, `listed_on`, `reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "listing_id": "1234567890",
  "title": "string",
  "url": "https://example.com/...",
  "location": "string",
  "description": "string",
  "price": {
    "current_price": 0.0,
    "min_price": 0.0,
    "max_price": 0.0,
    "original_price": 0.0,
    "discount_percent": 0,
    "currency": "USD"
  },
  "availability": "string",
  "quantity_available": 0.0,
  "rating": 0.0,
  "review_count": 0.0,
  "category": "string",
  "breadcrumbs": [
    "string"
  ],
  "materials": [
    "string"
  ],
  "images": [
    "string"
  ],
  "variations": [
    {
      "name": "string",
      "options": [
        {
          "value": "string",
          "sold_out": false
        }
      ]
    }
  ],
  "shipping": {
    "cost": 0.0,
    "currency": "USD",
    "ships_from": "string",
    "ships_to": "string",
    "handling_days_min": 0.0,
    "handling_days_max": 0.0,
    "transit_days_min": 0.0,
    "transit_days_max": 0.0
  },
  "shop": {
    "name": "string",
    "shop_id": "1234567890",
    "url": "https://example.com/...",
    "logo": "string",
    "rating": 0.0,
    "review_count": 0,
    "sales": 0,
    "star_seller": false
  },
  "listed_on": "string",
  "reviews": [
    {
      "rating": 0.0,
      "date": "2026-01-01T12:00:00Z",
      "author": "string",
      "text": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Etsy Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/etsy/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.etsy.com/listing/1301860928/personalized-leather-duffle-bag-handmade"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
