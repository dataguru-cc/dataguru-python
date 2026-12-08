# Amazon Product Search API: Python example

Get an Amazon product's price, rating, reviews, variants and seller from its product URL.

A working Python example for the DataGuru **Amazon Product Search API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-products-search/
- Documentation: https://dataguru.cc/documentation/amazon-products-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Provide the full Amazon Product URL to scrape |

## Response

Top-level fields: `title`, `main_title`, `location`, `search_filter`, `product_information`, `parent_asin`, `brand`, `brand_url`, `price`, `price_symbol`, `median_price`, `median_price_savings_percentage`, `is_prime_exclusive`, `is_frequently_returned`, `is_amazon_choice`, `number_of_people_bought`, `shipping_info`, `delivery`, `availability_status`, `unqualified_buy_box`, `aplus`, `previous_price`, `is_coupon_exists`, `main_image`, `images_of_specified_asin`, `images`, `number_of_videos`, `media_block`, `average_rating`, `feature_bullets`, `total_reviews`, `customization_options`, `merchant_info`, `sold_by`, `purchase_options`, `ratings_distribution`, `customer_reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "title": "string",
  "main_title": "string",
  "location": "string",
  "search_filter": "string",
  "product_information": {},
  "parent_asin": "string",
  "brand": "string",
  "brand_url": "https://example.com/...",
  "price": "string",
  "price_symbol": "string",
  "median_price": "string",
  "median_price_savings_percentage": "string",
  "is_prime_exclusive": false,
  "is_frequently_returned": false,
  "is_amazon_choice": false,
  "number_of_people_bought": "string",
  "shipping_info": "string",
  "delivery": [
    "string"
  ],
  "availability_status": "string",
  "unqualified_buy_box": false,
  "aplus": false,
  "previous_price": "string",
  "is_coupon_exists": false,
  "main_image": "https://example.com/...",
  "images_of_specified_asin": [
    {}
  ],
  "images": [
    "https://example.com/..."
  ],
  "number_of_videos": 0,
  "media_block": [
    "string"
  ],
  "average_rating": "string",
  "feature_bullets": [
    "string"
  ],
  "total_reviews": "string",
  "customization_options": {},
  "merchant_info": {
    "sold_by": "string",
    "ships_from": "string"
  },
  "sold_by": "string",
  "purchase_options": [
    "string"
  ],
  "ratings_distribution": {
    "5_star": "string",
    "4_star": "string",
    "3_star": "string",
    "2_star": "string",
    "1_star": "string"
  },
  "customer_reviews": [
    {
      "user_name": "string",
      "rating": "string",
      "review_title": "string",
      "date": "2026-01-01T12:00:00Z",
      "review_snippet": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.amazon.com/Logitech-Wireless-Mouse-M185-Swift/dp/B004YAVF8I/ref=sr_1_1?dib=eyJ2IjoiMSJ9.0P4JRjoVwDFJUHZ3_u9cSo_V4-jIdvCoPNXHypowr5O9-zUqgykAycFSZ1yfRT88jlFn4I084fPzsvDCu0IIMVLziVY368NBA1lGyKAG7hK4bl34clMOuh4MSmZh1OF8Ip0pwslRtJrG7vwSpfCydTgUSDAKCUl_lgsrS1EhXRI_FeyTegbQVdeGq-hnR60SSn3TKwn1mEz5ibY2uAXFrJPTxlq-9O_KJYeij8xc7Rk.JoAR_4SslfT9bcafqePe5JVvppGjTf-wNvteZBPWUDQ&dib_tag=se&keywords=wireless+mouse&qid=1795005554&sr=8-1"}'
```

## Related APIs

- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
