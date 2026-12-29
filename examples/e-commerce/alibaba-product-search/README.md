# Alibaba Product Search API: Python example

Search Alibaba by keyword and get matching wholesale products with titles, price ranges, minimum order quantities, images, and supplier details.

A working Python example for the DataGuru **Alibaba Product Search API**, a Alibaba scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/alibaba-product-search/
- Documentation: https://dataguru.cc/documentation/alibaba-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/alibaba/products/search`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of search results to return (up to 40). Default: `24`. |
| `location` | string | no | Two-letter country code (default US). Prices and currency follow this country. |
| `query` | string | yes | Search keywords in English, e.g. "wireless headphones" |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "wireless headphones",
  "total_results": 78564,
  "returned_results": 24,
  "results": [
    {
      "product_id": "1601984906560",
      "title": "Fast Delivery Over Ear Stable Connection 5.3 Trucker Headset 30M Wireless Range Single Ear Headset With Windproof Mic",
      "url": "https://www.alibaba.com/product-detail/Fast-Delivery-Over-Ear-Stable-Connection_1601984906560.html",
      "price": {
        "min_price": 12.99,
        "max_price": 14.99,
        "formatted_price": "$12.99-14.99",
        "currency": "USD"
      },
      "min_order": "1,000 pieces",
      "image": "https://s.alicdn.com/@sc04/kf/H9e748416e6724263a65d6fd5c8d333d8j.png_220x220.png",
      "images": [
        "https://s.alicdn.com/@sc04/kf/H9e748416e6724263a65d6fd5c8d333d8j.png_220x220.png",
        "https://s.alicdn.com/@sc04/kf/Hb1d3b3490f31449196d367ea1b6d63e7B.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/H1fadf71f9f6842729a40f60116fcbacbV.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hcf2b99501cb94affa4a2890ee5c7a57co.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hfcc704296cca441fa72978310a79b463C.jpg_220x220.jpg"
      ],
      "supplier": {
        "name": "Shenzhen Link Dream Electronics Co., Ltd.",
        "url": "https://linkdream.en.alibaba.com/company_profile.html",
        "country": "CN",
        "years_on_platform": "14 yrs",
        "average_rating": 4.9,
        "review_count": 49
      },
      "sponsored": true
    },
    {
      "product_id": "1602044045280",
      "title": "Wholesale Items For Business ONIKUMA X92 Gaming Headphones With Mic RGB Colouring Light Wired High Quality 3.5mm For PS5 PS4",
      "url": "https://www.alibaba.com/product-detail/Wholesale-Items-For-Business-ONIKUMA-X92_1602044045280.html",
      "price": {
        "min_price": 6.41,
        "max_price": 7.44,
        "formatted_price": "$6.41-7.44",
        "currency": "USD"
      },
      "min_order": "200 pieces",
      "image": "https://s.alicdn.com/@sc04/kf/He0cac094f95844dc9b84b064a18a944dI.jpg_220x220.jpg",
      "images": [
        "https://s.alicdn.com/@sc04/kf/He0cac094f95844dc9b84b064a18a944dI.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hef3cf0c36b5d400fa32051977ead6bc6m.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/He5ad54e51acb48b98095a353d560146ea.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Ha382baa3b25a43d38ad0bd20b2015cd55.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/H7b789f328e3a446c9b12d9ac34aa5ae3T.jpg_220x220.jpg"
      ],
      "supplier": {
        "name": "Shenzhen Ouni Technology Co., Ltd.",
        "url": "https://oni-kuma.en.alibaba.com/company_profile.html",
        "country": "CN",
        "years_on_platform": "10 yrs",
        "average_rating": 4.9,
        "review_count": 10
      },
      "sponsored": true
    },
    {
      "product_id": "1601984954412",
      "title": "New Bee Unidirectional Mic Handsfree Driving Wireless Headset Single Ear Mono 5.3 Headphones For Semi Truck Drivers",
      "url": "https://www.alibaba.com/product-detail/New-Bee-Unidirectional-Mic-Handsfree-Driving_1601984954412.html",
      "price": {
        "min_price": 12.99,
        "max_price": 14.99,
        "formatted_price": "$12.99-14.99",
        "currency": "USD"
      },
      "min_order": "1,000 pieces",
      "image": "https://s.alicdn.com/@sc04/kf/H9f0c10a8b2894cd49b32cef4ae388f55F.jpg_220x220.jpg",
      "images": [
        "https://s.alicdn.com/@sc04/kf/H9f0c10a8b2894cd49b32cef4ae388f55F.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/H5cacb5d39f5d4f3f82c4e5c68e23db69K.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hde0334cbd5ce4e8686211c661fb2e763g.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Ha6717fde14df44918e957dfb29c70273t.jpg_220x220.jpg",
        "https://s.alicdn.com/@sc04/kf/Hb2e457b9084a4e53846359b9bd41151b2.jpg_220x220.jpg"
      ],
      "supplier": {
        "name": "Shenzhen Link Dream Electronics Co., Ltd.",
        "url": "https://linkdream.en.alibaba.com/company_profile.html",
        "country": "CN",
        "years_on_platform": "14 yrs",
        "average_rating": 4.9,
        "review_count": 49
      },
      "sponsored": true
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Alibaba Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/alibaba/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wireless headphones"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
