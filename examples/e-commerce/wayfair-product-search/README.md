# Wayfair Product Search API: Python example

Search Wayfair.com by keyword and get matching products with titles, brands, prices, ratings, review counts, images, and delivery details.

A working Python example for the DataGuru **Wayfair Product Search API**, a Wayfair scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/wayfair-product-search/
- Documentation: https://dataguru.cc/documentation/wayfair-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/wayfair/products/search`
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
| `limit` | integer | no | Maximum number of search results to return (up to 48). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "blue velvet armchair" |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `matched_category`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "sofa",
  "total_results": 240247,
  "returned_results": 24,
  "matched_category": "Sofas & Couches",
  "results": [
    {
      "product_id": "W009315804",
      "title": "Perdue 81.5\" Velvet Square Arm Convertible Sofa",
      "brand": "Mercury Row®",
      "url": "https://www.wayfair.com/furniture/pdp/mercury-row-perdue-815-velvet-square-arm-convertible-sofa-w009315804.html",
      "price": {
        "current_price": 359.99,
        "regular_price": 659.99,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.41,
        "review_count": 25752
      },
      "image": "https://assets.wfcdn.com/im/38717734/resize-h400-w400%5Ecompr-r85/2751/275148167/Perdue+81.5%22+Velvet+Square+Arm+Convertible+Sofa.jpg",
      "badge": "Sale",
      "options": "7 Colors",
      "shipping": "FREE 1-Day Delivery",
      "delivery_estimate": "Get it Tomorrow",
      "stock_message": "311 Left in Stock",
      "sponsored": false
    },
    {
      "product_id": "W110562316",
      "title": "Oliver 3-Person Sofa",
      "brand": "Ebern Designs",
      "url": "https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-3-person-sofa-w110562316.html",
      "price": {
        "current_price": 479.99,
        "regular_price": 699.99,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.4,
        "review_count": 2706
      },
      "image": "https://assets.wfcdn.com/im/49910830/resize-h400-w400%5Ecompr-r85/2733/273390357/Oliver+3-Person+Sofa.jpg",
      "badge": "Holiday Deal Week",
      "options": "15 Colors",
      "shipping": "FREE 3-Day Delivery",
      "delivery_estimate": "Get it by Fri, Dec 18",
      "stock_message": "604 Left in Stock",
      "sponsored": false
    },
    {
      "product_id": "W004081673",
      "title": "Bridgeview Leather Mid Century Modern Upholstered Square Arm Sofa or Loveseat",
      "brand": "George Oliver",
      "url": "https://www.wayfair.com/furniture/pdp/george-oliver-bridgeview-leather-mid-century-modern-upholstered-square-arm-sofa-or-loveseat-w004081673.html",
      "price": {
        "current_price": 359.99,
        "regular_price": 699.0,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.31,
        "review_count": 1590
      },
      "image": "https://assets.wfcdn.com/im/05583791/resize-h400-w400%5Ecompr-r85/4242/424223157/Bridgeview+Leather+Mid+Century+Modern+Upholstered+Square+Arm+Sofa+or+Loveseat.jpg",
      "badge": "Holiday Deal Week",
      "options": "9 Colors, 2 Sizes",
      "shipping": "FREE 2-Day Delivery",
      "delivery_estimate": "Get it by Thu, Dec 17",
      "stock_message": "336 Left in Stock",
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Wayfair Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wayfair/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "blue velvet armchair"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
