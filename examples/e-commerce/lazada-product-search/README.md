# Lazada Product Search API: Python example

Search Lazada in Singapore, Malaysia, the Philippines, Thailand, Vietnam or Indonesia by keyword and get matching products with titles, prices, discounts, ratings, units sold, images and sellers.

A working Python example for the DataGuru **Lazada Product Search API**, a Lazada scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/lazada-product-search/
- Documentation: https://dataguru.cc/documentation/lazada-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/lazada/products/search`
- Price: $0.129 per successful request ($129.00 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Two-letter code of the Lazada country site to search (SG, MY, PH, TH, VN or ID; default SG). Prices are in that country's currency. |
| `query` | string | yes | Search keywords, e.g. "xiaomi band" |

## Response

Top-level fields: `query`, `location`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "xiaomi band",
  "location": "SG",
  "total_results": 4080,
  "returned_results": 24,
  "results": [
    {
      "product_id": "3474455104",
      "sku_id": "125037587415",
      "title": "[New Launch] Xiaomi Smart Band 11 & 10 | 1.72\" AMOLED, 21-Day Battery, 150+ Sports Modes, Heart Rate & Sleep Tracking, 5ATM",
      "url": "https://www.lazada.sg/products/pdp-i3474455104.html",
      "brand": "Xiaomi",
      "price": {
        "current_price": 75.9,
        "original_price": 119,
        "formatted_price": "$75.90",
        "formatted_original_price": null,
        "discount": "36% Off",
        "currency": "SGD"
      },
      "rating": 4.98,
      "review_count": 190,
      "sold": "748 sold",
      "image": "https://sg-live-01.slatic.net/p/40bdfea48a0b03173c08601e882f0db6.jpg",
      "seller": {
        "name": "Xiaomi Official Store",
        "id": "1493712082"
      },
      "ships_from": "Singapore",
      "in_stock": true,
      "sponsored": false
    },
    {
      "product_id": "3302822313",
      "sku_id": "22169359400",
      "title": "【NEW LAUNCH】Xiaomi Smart Band 11 Active/ 9 Active | 1.47\" 60Hz colour display, Supports 50 sports modes, Health monitoring, 5ATM water resistant",
      "url": "https://www.lazada.sg/products/pdp-i3302822313.html",
      "brand": "Xiaomi",
      "price": {
        "current_price": 29.9,
        "original_price": 53.9,
        "formatted_price": "$29.90",
        "formatted_original_price": null,
        "discount": "45% Off",
        "currency": "SGD"
      },
      "rating": 4.95,
      "review_count": 592,
      "sold": "3.3K sold",
      "image": "https://sg-live-01.slatic.net/p/9013da79bb85dda72b31c5bacd8e3f76.jpg",
      "seller": {
        "name": "Xiaomi Official Store",
        "id": "1493712082"
      },
      "ships_from": "Singapore",
      "in_stock": true,
      "sponsored": false
    },
    {
      "product_id": "13693524877",
      "sku_id": "124575941283",
      "title": "Xiaomi Smart Band 10",
      "url": "https://www.lazada.sg/products/pdp-i13693524877.html",
      "brand": "Xiaomi",
      "price": {
        "current_price": 74.9,
        "original_price": 156,
        "formatted_price": "$74.90",
        "formatted_original_price": null,
        "discount": "52% Off",
        "currency": "SGD"
      },
      "rating": 5,
      "review_count": 11,
      "sold": "50 sold",
      "image": "https://sg-live-01.slatic.net/p/318361eaa0fabfe9efc2fcdc801466d9.jpg",
      "seller": {
        "name": "Xiaomi SG WNP Authorised Store",
        "id": "1789888050"
      },
      "ships_from": "Singapore",
      "in_stock": true,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Lazada Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/lazada/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "xiaomi band"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
