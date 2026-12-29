# ASOS Product Details API: Python example

Get product details from an ASOS product URL, including price and discount, stock per size, colour, description, fit and care information, materials, ratings and recent reviews, and images.

A working Python example for the DataGuru **ASOS Product Details API**, a ASOS scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/asos-product-details/
- Documentation: https://dataguru.cc/documentation/asos-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/asos/products/details`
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
| `location` | string | no | Two-letter country code of the ASOS store to read prices and stock from (default US). Supported: US, GB, AU, FR, DE, AT, IT, ES, NL, SE, DK, PL, PR. |
| `product_url` | string | yes | Full ASOS product URL (e.g. https://www.asos.com/us/collusion/collusion-wide-leg-chambray-denim-jeans-in-rinse-wash/prd/210425806). |

## Response

Top-level fields: `product_id`, `product_code`, `title`, `brand`, `url`, `location`, `store`, `price`, `in_stock`, `is_restocking_soon`, `is_discontinued`, `selling_fast`, `colour`, `total_colours`, `gender`, `product_type`, `fit_type`, `one_size`, `sizes`, `description`, `description_points`, `brand_description`, `size_and_fit`, `care_info`, `materials`, `country_of_manufacture`, `rating`, `recent_reviews`, `breadcrumbs`, `images`, `video`, `save_count`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "210227367",
  "product_code": "154763654",
  "title": "ASOS DESIGN relaxed tapered jeans in vintage light wash blue",
  "brand": "ASOS DESIGN",
  "url": "https://www.asos.com/us/asos-design/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/prd/210227367",
  "location": "US",
  "store": "US",
  "price": {
    "current_price": 27.49,
    "formatted_current_price": "$27.49",
    "original_price": 54.99,
    "formatted_original_price": "$54.99",
    "discount_percent": 50,
    "lowest_price_30_days": 27.49,
    "currency": "USD",
    "on_sale": true,
    "is_outlet_price": false
  },
  "in_stock": true,
  "is_restocking_soon": false,
  "is_discontinued": false,
  "selling_fast": false,
  "colour": "LIGHT WASH BLUE",
  "total_colours": 1,
  "gender": "Men",
  "product_type": "Jeans",
  "fit_type": "Tapered",
  "one_size": false,
  "sizes": [
    {
      "variant_id": "210227380",
      "size": "W28 L30",
      "brand_size": "W28 L30",
      "colour": "LIGHT WASH BLUE",
      "sku": "154763676",
      "in_stock": false,
      "low_in_stock": false,
      "price": 27.49
    },
    {
      "variant_id": "210227394",
      "size": "W28 L32",
      "brand_size": "W28 L32",
      "colour": "LIGHT WASH BLUE",
      "sku": "154763688",
      "in_stock": true,
      "low_in_stock": true,
      "price": 27.49
    },
    {
      "variant_id": "210227376",
      "size": "W30 L30",
      "brand_size": "W30 L30",
      "colour": "LIGHT WASH BLUE",
      "sku": "154763694",
      "in_stock": false,
      "low_in_stock": false,
      "price": 27.49
    }
  ],
  "description": "Jeans by ASOS DESIGN Relaxed, tapered fit Regular rise Belt loops Concealed fly Five pockets",
  "description_points": [
    "Jeans by ASOS DESIGN",
    "Relaxed, tapered fit",
    "Regular rise",
    "Belt loops",
    "Concealed fly"
  ],
  "brand_description": "This is ASOS DESIGN – your go-to for all the latest trends, no matter who you are, where you’re from and what you’re up to. Exclusive to ASOS, our universal brand is here for you, and comes in Plus and Tall. Created by us, styled by you.",
  "size_and_fit": "Model's height: 185.5cm / 6'1\" Model is wearing: W32 L32",
  "care_info": "Machine wash according to instructions on care labels",
  "materials": "Non-stretch denim: light-blue wash Main: 100% Cotton.",
  "country_of_manufacture": "BD",
  "rating": {
    "average": 3,
    "review_count": 5,
    "percentage_recommended": null,
    "distribution": {
      "1": 2,
      "2": 0,
      "3": 1,
      "4": 0,
      "5": 2
    }
  },
  "recent_reviews": [
    {
      "rating": 1,
      "title": "Ordered for next delivery and still not received",
      "text": "Paid extra for next day delivery last Thursday and still not received item which was purchased for a birthday present and which will now arrive too late.",
      "date": "2026-11-03",
      "verified_purchase": true
    },
    {
      "rating": 3,
      "title": null,
      "text": "Unrealistic image. Definitely not relaxed tapered. More wide fit/baggy. I still wear them but wish the picture was more realistic.",
      "date": "2026-08-28",
      "verified_purchase": false
    },
    {
      "rating": 5,
      "title": null,
      "text": null,
      "date": "2026-12-05",
      "verified_purchase": true
    }
  ],
  "breadcrumbs": [
    "Men",
    "Jeans",
    "ASOS DESIGN relaxed tapered jeans in vintage light wash blue"
  ],
  "images": [
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-1-lightwashblue",
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-2",
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-3",
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-4",
    "https://images.asos-media.com/products/asos-design-relaxed-tapered-jeans-in-vintage-light-wash-blue/210227367-5"
  ],
  "video": "https://www.asos-video.com/video/upload/f_auto:video/q_auto/t_medium_product_video/c_fill,w_576/210227367-catwalk?_a=DATC+piwZAA0",
  "save_count": 253,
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

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
