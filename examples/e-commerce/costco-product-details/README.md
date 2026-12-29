# Costco Product Details API: Python example

Get product details from a Costco.com product URL, including price, ratings, features, specifications and images.

A working Python example for the DataGuru **Costco Product Details API**, a Costco scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/costco-product-details/
- Documentation: https://dataguru.cc/documentation/costco-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/costco/products/details`
- Price: $0.0031 per successful request ($3.10 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Full Costco product URL (e.g. https://www.costco.com/p/-/costco-shop-card/10024438). |

## Response

Top-level fields: `item_number`, `sku`, `title`, `brand`, `url`, `description`, `features`, `price`, `rating`, `images`, `categories`, `specifications`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "item_number": "100334841",
  "sku": "692731",
  "title": "Kirkland Signature, Organic Extra Virgin Olive Oil, 2 L",
  "brand": "Kirkland Signature",
  "url": "https://www.costco.com/p/-/kirkland-signature-organic-extra-virgin-olive-oil-2-l/100334841",
  "description": "Kirkland Signature, Organic Extra Virgin Olive Oil, 2 L, Organic Extra Virgin Olive Oil, 2 Liter Plastic Bottle, Cold Extracted, USDA Organic, Kosher",
  "features": [
    "Organic Extra Virgin Olive Oil",
    "2 Liter Plastic Bottle",
    "Cold Extracted",
    "USDA Organic",
    "Kosher"
  ],
  "price": {
    "current_price": 20.99,
    "currency": "USD"
  },
  "rating": {
    "average_rating": 4.8,
    "review_count": 6594
  },
  "images": [
    "https://gdx-assets.costco.com/adobe/assets/urn:aaid:aem:9f0f1e02-e539-4c65-a62d-2920d7279919/as/100334841-847__1.avif",
    "https://gdx-assets.costco.com/adobe/assets/urn:aaid:aem:06b96ec0-557c-4c8f-8d41-c68eba1cb5a3/as/100334841-847__2.avif"
  ],
  "categories": [
    "Grocery & Household Essentials",
    "Pantry & Dry Goods",
    "Vinegar & Cooking Oil"
  ],
  "specifications": {
    "Brand": "Kirkland Signature",
    "Dietary Features": "Organic",
    "Container Size": "2 L",
    "Quantity": "1 Bottle(s)"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Costco Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/costco/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.costco.com/p/-/costco-shop-card/10024438"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
