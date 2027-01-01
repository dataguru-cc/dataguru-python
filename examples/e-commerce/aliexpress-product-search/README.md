# AliExpress Product Search API: Python example

Search AliExpress by keyword and get matching products with titles, prices, discounts, ratings, units sold, images, and shipping details.

A working Python example for the DataGuru **AliExpress Product Search API**, a AliExpress scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/aliexpress-product-search/
- Documentation: https://dataguru.cc/documentation/aliexpress-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/aliexpress/products/search`
- Price: $0.0009 per successful request ($0.90 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of search results to return (up to 60). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). Prices, currency and title language follow this country. |
| `query` | string | yes | Search keywords, e.g. "bluetooth headphones" |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `result_type`, `related_searches`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "phone case",
  "total_results": 83678,
  "returned_results": 24,
  "related_searches": [
    "glass phone case",
    "medical phone case",
    "fashion phone case",
    "lg phone case",
    "india phone case"
  ],
  "results": [
    {
      "product_id": "3256812962226302",
      "title": "Sanrio Melody Kuromi Cinnamoroll Floral Clear Case for iPhone 17 Air 16 15 14 Plus 13 12 11 Pro Max X XS XR SE 2020 7 8 Silicone",
      "url": "https://www.aliexpress.com/item/3256812962226302.html",
      "price": {
        "current_price": 1.09,
        "formatted_price": "US $1.09",
        "discount_percent": 86,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.9
      },
      "units_sold": "755 sold",
      "image": "https://ae-pic-a1.aliexpress-media.com/kf/S2e1597f7fc014a9a89e185cdb423fc21u.jpg",
      "images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/S2e1597f7fc014a9a89e185cdb423fc21u.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sde0d27dadb9d44a9908df1a8dfb6b4ae3.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S5cac7b3040064a40bc74faa80f89f22dZ.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sc04fdbbb00184243844ee0e07836df0cE.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S72b5499e402f44abbfe02df4bd142229j.jpg"
      ],
      "free_shipping": true,
      "delivery_estimate": "Fastest delivery in 7 days",
      "attributes": [
        "Sanrio",
        "Transparent",
        "Phone Cases",
        "iPhone 14 Pro Max",
        "X500 Pro Max"
      ],
      "badges": [
        "$6.86 saved",
        "New shoppers - $6.86",
        "Extra 2% off with coins"
      ],
      "sponsored": false
    },
    {
      "product_id": "3256813091598934",
      "title": "INS Korean Simple Blue Pink Bow Girl Mirror Cute Phone Case For iPhone 17 16 15 Pro Max 14 13 12 11 XS XR X 7 8 Plus TPU Cover",
      "url": "https://www.aliexpress.com/item/3256813091598934.html",
      "price": {
        "current_price": 1.09,
        "formatted_price": "US $1.09",
        "discount_percent": 71,
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.9
      },
      "units_sold": "1K+ sold",
      "image": "https://ae-pic-a1.aliexpress-media.com/kf/Sd58da08b5ba94a8ca1e95899d8680f30s.jpg",
      "images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/Sd58da08b5ba94a8ca1e95899d8680f30s.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S17686058394849e99cb322522b477d59v.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sab2748204c3248eca4969fa2a19b44e0x.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S79ed6022f3aa443ba29ff93f513328bcd.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S2d4be4d6d4ff4264ad2261a9cba086aaw.jpg"
      ],
      "free_shipping": true,
      "delivery_estimate": "Fastest delivery in 7 days",
      "attributes": [
        "iPhone17",
        "iPhone17 Pro",
        "iPhone17 Pro Max",
        "APPLE",
        "Plastic"
      ],
      "badges": [
        "$2.68 saved",
        "New shoppers - $2.68",
        "Extra 2% off with coins"
      ],
      "sponsored": false
    },
    {
      "product_id": "3256812317475150",
      "title": "Luxury Leopard Print Plush Phone Case For Samsung Galaxy Z Flip 8 3 4 5 7 FE With Love Heart Pendant Shockproof Protective Cover",
      "url": "https://www.aliexpress.com/item/3256812317475150.html",
      "price": {
        "current_price": 1.09,
        "formatted_price": "US $1.09",
        "discount_percent": 91,
        "currency": "USD"
      },
      "rating": {
        "average_rating": null
      },
      "units_sold": "46 sold",
      "image": "https://ae-pic-a1.aliexpress-media.com/kf/Sdc7c7ad160ae4780b38d1bd57d5a8fb4s.jpg",
      "images": [
        "https://ae-pic-a1.aliexpress-media.com/kf/Sdc7c7ad160ae4780b38d1bd57d5a8fb4s.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S4d586e2b231740ef9658a1ea1857c969d.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sd09832efc3f94b2084f92aa1d6bc611b3.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/Sd036ccabf8df4b32bf188c44000ea9bej.jpg",
        "https://ae-pic-a1.aliexpress-media.com/kf/S92618041817f42c289e72f0b882ad914B.jpg"
      ],
      "free_shipping": true,
      "delivery_estimate": "Fastest delivery in 7 days",
      "attributes": [
        "SAMSUNG",
        "iPhone Cases",
        "Phone Cases",
        "Plush",
        "With Lanyard Accessory"
      ],
      "badges": [
        "$11.34 saved",
        "New shoppers - $11.34",
        "Save $11.34",
        "Extra 1% off with coins"
      ],
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "AliExpress Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/aliexpress/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bluetooth headphones"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
