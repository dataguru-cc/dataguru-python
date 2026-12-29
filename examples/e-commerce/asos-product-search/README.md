# ASOS Product Search API: Python example

Search ASOS by keyword and get matching fashion products with titles, brands, prices and discounts, colours, images and selling-fast flags.

A working Python example for the DataGuru **ASOS Product Search API**, a ASOS scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/asos-product-search/
- Documentation: https://dataguru.cc/documentation/asos-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/asos/products/search`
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
| `limit` | integer | no | Maximum number of search results to return (up to 200). Default: `48`. |
| `location` | string | no | Two-letter country code of the ASOS store to search (default US). Supported: US, GB, AU, FR, DE, AT, IT, ES, NL, SE, DK, PL, PR. Prices are in that store's currency. |
| `query` | string | yes | Search keywords, e.g. "wide leg jeans" |

## Response

Top-level fields: `query`, `location`, `store`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "jeans sale",
  "location": "US",
  "store": "US",
  "total_results": 1457,
  "returned_results": 48,
  "results": [
    {
      "product_id": "210189105",
      "title": "Topshop Cinch low rise relaxed jeans in bone",
      "brand": "Topshop",
      "url": "https://www.asos.com/us/topshop/topshop-cinch-low-rise-relaxed-jeans-in-bone/prd/210189105",
      "price": {
        "current_price": 40.0,
        "formatted_current_price": "$40.00",
        "original_price": 80.0,
        "discount_percent": 50,
        "lowest_price_30_days": 40.0,
        "currency": "USD",
        "on_sale": true,
        "is_outlet_price": false
      },
      "colour": "Bone",
      "colour_way_id": "210189140",
      "has_more_colours": false,
      "product_code": "154645328",
      "image": "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-1-bone",
      "additional_images": [
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-2",
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-3",
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-4",
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-5",
        "https://images.asos-media.com/products/topshop-cinch-low-rise-relaxed-jeans-in-bone/210189105-6"
      ],
      "video": "https://www.asos-video.com/video/upload/q_auto/t_legacy_product_video/210189105-catwalk",
      "is_selling_fast": true,
      "is_restocking_soon": false,
      "is_new": false,
      "sponsored": false
    },
    {
      "product_id": "209749086",
      "title": "Topshop Ember low rise relaxed straight leg jeans in indigo rinse",
      "brand": "Topshop",
      "url": "https://www.asos.com/us/topshop/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/prd/209749086",
      "price": {
        "current_price": 40.0,
        "formatted_current_price": "$40.00",
        "original_price": 80.0,
        "discount_percent": 50,
        "lowest_price_30_days": 40.0,
        "currency": "USD",
        "on_sale": true,
        "is_outlet_price": false
      },
      "colour": "Dark blue",
      "colour_way_id": "209749087",
      "has_more_colours": false,
      "product_code": "152831268",
      "image": "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-1-darkblue",
      "additional_images": [
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-2",
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-3",
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-4",
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-5",
        "https://images.asos-media.com/products/topshop-ember-low-rise-relaxed-straight-leg-jeans-in-indigo-rinse/209749086-6"
      ],
      "video": null,
      "is_selling_fast": true,
      "is_restocking_soon": false,
      "is_new": false,
      "sponsored": false
    },
    {
      "product_id": "208991397",
      "title": "ASOS DESIGN slim barrel jeans in mid blue",
      "brand": "ASOS DESIGN",
      "url": "https://www.asos.com/us/asos-design/asos-design-slim-barrel-jeans-in-mid-blue/prd/208991397",
      "price": {
        "current_price": 29.99,
        "formatted_current_price": "$29.99",
        "original_price": 59.99,
        "discount_percent": 50,
        "lowest_price_30_days": 29.99,
        "currency": "USD",
        "on_sale": true,
        "is_outlet_price": false
      },
      "colour": "MID BLUE",
      "colour_way_id": "208991404",
      "has_more_colours": false,
      "product_code": "149040859",
      "image": "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-1-midblue",
      "additional_images": [
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-2",
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-3",
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-4",
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-5",
        "https://images.asos-media.com/products/asos-design-slim-barrel-jeans-in-mid-blue/208991397-6"
      ],
      "video": "https://www.asos-video.com/video/upload/q_auto/t_legacy_product_video/208991397-catwalk",
      "is_selling_fast": true,
      "is_restocking_soon": false,
      "is_new": false,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "ASOS Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/asos/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wide leg jeans"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
