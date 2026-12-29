# Amazon Best Sellers API: Python example

Get the current Amazon Best Sellers ranking for a category, with rank, title, price and rating.

A working Python example for the DataGuru **Amazon Best Sellers API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-bestsellers/
- Documentation: https://dataguru.cc/documentation/amazon-bestsellers/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/bestsellers`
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
| `category` | string | yes | Amazon Best Sellers category slug as it appears in the URL, e.g. electronics, books, toys-and-games. |
| `limit` | integer | no | Maximum number of ranked products to return (1-50). Default: `10`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |

## Response

Top-level fields: `bestseller_type`, `category_id`, `category`, `title`, `results`, `pagination`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "bestseller_type": "bestsellers",
  "category_id": "electronics",
  "category": "Electronics",
  "title": "Amazon Best Sellers: Best Electronics",
  "results": [
    {
      "type": "bestsellers",
      "rank": 1,
      "title": "blink plus plan with monthly auto-renewal",
      "asin": "B08JHCVHTY",
      "url": "https://www.amazon.com/Blink-Plus-Plan-monthly-auto-renewal/dp/B08JHCVHTY/ref=zg_bs_g_electronics_d_sccl_1/132-7877621-5424250?psc=1",
      "image": "https://images-na.ssl-images-amazon.com/images/I/31YHGbJsldL._AC_UL300_SR300,200_.png",
      "stars": 4.4,
      "total_reviews": 282717,
      "price": "$11.99",
      "extracted_price": 11.99,
      "position": 1
    },
    {
      "type": "bestsellers",
      "rank": 2,
      "title": "Apple AirPods Pro 3 Wireless Earbuds with Active Noise Cancellation | Live Translation, Heart Rate Sensing, Hearing Aid Feature, Bluetooth Headphones, Spatial Audio, USB-C Charging",
      "asin": "B0FQFB8FMG",
      "url": "https://www.amazon.com/Apple-Cancellation-Translation-Headphones-High-Fidelity/dp/B0FQFB8FMG/ref=zg_bs_g_electronics_d_sccl_2/132-7877621-5424250?psc=1",
      "image": "https://images-na.ssl-images-amazon.com/images/I/61solmQSSlL._AC_UL300_SR300,200_.jpg",
      "stars": 4.5,
      "total_reviews": 19769,
      "price": "$149.00",
      "extracted_price": 149.0,
      "position": 2
    },
    {
      "type": "bestsellers",
      "rank": 3,
      "title": "Apple AirTag (2nd Generation): Tracker for Keychain, Wallet, and More; Locator with Sound; Simple One-Tap Setup with iPhone or iPad; Key Finder with up to 1.5X Precision Finding Range",
      "asin": "B0GJTFXNRX",
      "url": "https://www.amazon.com/Apple-AirTag-2nd-Generation-Precision/dp/B0GJTFXNRX/ref=zg_bs_g_electronics_d_sccl_3/132-7877621-5424250?psc=1",
      "image": "https://images-na.ssl-images-amazon.com/images/I/61Qd9Z9caRL._AC_UL300_SR300,200_.jpg",
      "stars": 4.6,
      "total_reviews": 14855,
      "price": "$4500",
      "extracted_price": 4500.0,
      "position": 3
    }
  ],
  "pagination": {
    "current_page": 1,
    "total_pages": 2
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Best Sellers",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/bestsellers" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "electronics"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
