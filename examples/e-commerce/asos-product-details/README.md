# ASOS Product Details API: Python example

Get product details from an ASOS product URL, including price and discount, stock per size, colour, description, fit and care information, materials, ratings and recent reviews, and images.

A working Python example for the DataGuru **ASOS Product Details API**, a ASOS scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/asos-product-details/
- Documentation: https://dataguru.cc/documentation/asos-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/asos/products/details`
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
| `location` | string | no | Two-letter country code of the ASOS store to read prices and stock from (default US). Supported: US, GB, AU, FR, DE, AT, IT, ES, NL, SE, DK, PL, PR. |
| `product_url` | string | yes | Full ASOS product URL (e.g. https://www.asos.com/us/collusion/collusion-wide-leg-chambray-denim-jeans-in-rinse-wash/prd/210425806). |

## Response

Top-level fields: `product_id`, `product_code`, `title`, `brand`, `url`, `location`, `store`, `price`, `in_stock`, `is_restocking_soon`, `is_discontinued`, `selling_fast`, `colour`, `total_colours`, `gender`, `product_type`, `fit_type`, `one_size`, `sizes`, `description`, `description_points`, `brand_description`, `size_and_fit`, `care_info`, `materials`, `country_of_manufacture`, `rating`, `recent_reviews`, `breadcrumbs`, `images`, `video`, `save_count`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "product_code": "string",
  "title": "string",
  "brand": "string",
  "url": "https://example.com/...",
  "location": "string",
  "store": "string",
  "price": {
    "current_price": 0.0,
    "formatted_current_price": "string",
    "original_price": 0.0,
    "formatted_original_price": "string",
    "discount_percent": 0,
    "lowest_price_30_days": 0.0,
    "currency": "USD",
    "on_sale": false,
    "is_outlet_price": false
  },
  "in_stock": false,
  "is_restocking_soon": false,
  "is_discontinued": false,
  "selling_fast": false,
  "colour": "string",
  "total_colours": 0,
  "gender": "string",
  "product_type": "string",
  "fit_type": "string",
  "one_size": false,
  "sizes": [
    {
      "variant_id": "1234567890",
      "size": "string",
      "brand_size": "string",
      "colour": "string",
      "sku": "string",
      "in_stock": false,
      "low_in_stock": false,
      "price": 0.0
    }
  ],
  "description": "string",
  "description_points": [
    "string"
  ],
  "brand_description": "string",
  "size_and_fit": "string",
  "care_info": "string",
  "materials": "string",
  "country_of_manufacture": "string",
  "rating": {
    "average": 0.0,
    "review_count": 0,
    "percentage_recommended": 0.0,
    "distribution": {}
  },
  "recent_reviews": [
    {
      "rating": 0,
      "title": "string",
      "text": "string",
      "date": "2026-01-01T12:00:00Z",
      "verified_purchase": false
    }
  ],
  "breadcrumbs": [
    "string"
  ],
  "images": [
    "string"
  ],
  "video": "string",
  "save_count": 0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "ASOS Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/asos/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.asos.com/us/collusion/collusion-wide-leg-chambray-denim-jeans-in-rinse-wash/prd/210425806"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
