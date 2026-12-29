# Flipkart Product Search API: Python example

Search Flipkart (India) by keyword and get matching products with titles, prices in INR, discounts, ratings, key specifications, images and badges.

A working Python example for the DataGuru **Flipkart Product Search API**, a Flipkart scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/flipkart-product-search/
- Documentation: https://dataguru.cc/documentation/flipkart-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/flipkart/products/search`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `query` | string | yes | Search keywords, e.g. "iphone" |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "iphone",
  "total_results": 428,
  "returned_results": 24,
  "results": [
    {
      "product_id": "MOBHQV9YCUG4ZQZK",
      "listing_id": "LSTMOBHQV9YCUG4ZQZKUTWGGY",
      "title": "Apple iPhone 17 (Black, 256 GB)",
      "subtitle": null,
      "brand": "Apple",
      "url": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
      "price": {
        "current_price": 89100,
        "original_price": 99900,
        "discount_percent": 10,
        "currency": "INR"
      },
      "rating": 4.6,
      "rating_count": 53085,
      "review_count": 3638,
      "image": "https://rukmini1.flixcart.com/image/832/832/xif0q/mobile/2/p/o/-original-imahqvad9pbyujab.jpeg?q=70",
      "key_specs": [
        "256 GB ROM",
        "16.0 cm (6.3 inch) Super Retina XDR Display",
        "48MP + 48MP | 18MP Front Camera",
        "A19 Chip, 6 Core Processor Processor"
      ],
      "category": "Handset",
      "in_stock": true,
      "flipkart_assured": true,
      "sponsored": false
    },
    {
      "product_id": "MOBHQV9YDG7CGRAM",
      "listing_id": "LSTMOBHQV9YDG7CGRAMOQWOKL",
      "title": "Apple iPhone 17 (Lavender, 256 GB)",
      "subtitle": null,
      "brand": "Apple",
      "url": "https://www.flipkart.com/apple-iphone-17-lavender-256-gb/p/itm5c650337c09ee?pid=MOBHQV9YDG7CGRAM",
      "price": {
        "current_price": 89100,
        "original_price": 99900,
        "discount_percent": 10,
        "currency": "INR"
      },
      "rating": 4.6,
      "rating_count": 53085,
      "review_count": 3638,
      "image": "https://rukmini1.flixcart.com/image/832/832/xif0q/mobile/0/a/f/-original-imahqvadmn9uydqz.jpeg?q=70",
      "key_specs": [
        "256 GB ROM",
        "16.0 cm (6.3 inch) Super Retina XDR Display",
        "48MP + 48MP | 18MP Front Camera",
        "A19 Chip, 6 Core Processor Processor"
      ],
      "category": "Handset",
      "in_stock": true,
      "flipkart_assured": true,
      "sponsored": false
    },
    {
      "product_id": "MOBHQV9YAZYYWY8A",
      "listing_id": "LSTMOBHQV9YAZYYWY8A6D2THC",
      "title": "Apple iPhone 17 (White, 256 GB)",
      "subtitle": null,
      "brand": "Apple",
      "url": "https://www.flipkart.com/apple-iphone-17-white-256-gb/p/itm68ad8410784c7?pid=MOBHQV9YAZYYWY8A",
      "price": {
        "current_price": 89100,
        "original_price": 99900,
        "discount_percent": 10,
        "currency": "INR"
      },
      "rating": 4.6,
      "rating_count": 53085,
      "review_count": 3638,
      "image": "https://rukmini1.flixcart.com/image/832/832/xif0q/mobile/q/x/x/-original-imahqvadj2sps3vz.jpeg?q=70",
      "key_specs": [
        "256 GB ROM",
        "16.0 cm (6.3 inch) Super Retina XDR Display",
        "48MP + 48MP | 18MP Front Camera",
        "A19 Chip, 6 Core Processor Processor"
      ],
      "category": "Handset",
      "in_stock": true,
      "flipkart_assured": true,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Flipkart Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/flipkart/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "iphone"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
