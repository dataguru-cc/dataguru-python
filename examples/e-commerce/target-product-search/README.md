# Target Product Search API: Python example

Search Target.com by keyword and get matching products with titles, prices, ratings, review counts, images, and specifications.

A working Python example for the DataGuru **Target Product Search API**, a Target scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/target-product-search/
- Documentation: https://dataguru.cc/documentation/target-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/target/products/search`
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
| `limit` | integer | no | Maximum number of search results to return. Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "airpods" |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `source`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "airpods",
  "total_results": 24,
  "returned_results": 24,
  "source": "target_web_api",
  "results": [
    {
      "tcin": "80585769",
      "title": "Apple AirPods Max 2 - Midnight",
      "brand": "Apple",
      "url": "https://www.target.com/p/apple-airpods-max-160-2-160-midnight/-/A-80585769",
      "price": {
        "formatted_current_price": "$499.99",
        "formatted_comparison_price": "$549.99",
        "current_retail": 499.99,
        "reg_retail": 549.99,
        "price_type": "sale",
        "currency": "USD",
        "on_sale": true
      },
      "rating": 3.63,
      "reviews_count": 162,
      "image": "https://target.scene7.com/is/image/Target/GUEST_42c8aea9-c986-478e-97cb-9c900c281931",
      "badges": [],
      "bullet_descriptions": [
        "Weight: .85 Pounds",
        "Product Model: Apple AirPods Max 2 (2026)",
        "Water Resistance: No Water Resistance Rating",
        "Ear Cushion Material: Textile",
        "Electronics Condition: New"
      ],
      "specifications": {
        "Weight": ".85 Pounds",
        "Product Model": "Apple AirPods Max 2 (2026)",
        "Water Resistance": "No Water Resistance Rating",
        "Ear Cushion Material": "Textile",
        "Electronics Condition": "New",
        "Electronics Features": "Siri Built-in, Volume Control, Built-In Microphone, In-Ear Speaker",
        "Connection Type": "USB-C",
        "Wireless Technology": "Bluetooth",
        "Package Quantity": "1",
        "Compatible With": "Apple iOS",
        "Voice assistant built-in": "Siri Built-in",
        "Model name": "AirPods Max 2",
        "Noise Canceling": "Noise Canceling",
        "Microphone": "Built-In Microphone",
        "Maximum Battery Charge Life": "20 Hours",
        "Wireless Type": "True Wireless",
        "Battery": "1 Lithium Ion, Required, Installed",
        "Warranty": "1 Year Limited Warranty. To obtain a copy of the manufacturer's or supplier's warranty for this item prior to purchasing the item, please call Target Guest Services at 1-800-591-3869"
      },
      "dpci": "057-10-1513",
      "upc": "",
      "in_stock": true
    },
    {
      "tcin": "85811372",
      "title": "AppleCare+ for Airpods 2-Year Accidental Damage Coverage",
      "brand": "Apple",
      "url": "https://www.target.com/p/applecare-for-airpods-2-year-accidental-damage-coverage/-/A-85811372",
      "price": {
        "formatted_current_price": "$29.00",
        "formatted_comparison_price": "",
        "current_retail": 29.0,
        "reg_retail": 29.0,
        "price_type": "reg",
        "currency": "USD",
        "on_sale": false
      },
      "rating": 3.0,
      "reviews_count": 6,
      "image": "https://target.scene7.com/is/image/Target/GUEST_95b0fe01-f1c1-48fa-9161-1a17fbd4318a",
      "badges": [],
      "bullet_descriptions": [
        "Benefits: Protect Your Device With Coverage From Apple",
        "Support: Online",
        "Includes: Unlimited Repairs for Accidental Damage",
        "Minimum Qualifying Item Price: 1",
        "Maximum Qualifying Item Price: 3000"
      ],
      "specifications": {
        "Benefits": "Protect Your Device With Coverage From Apple",
        "Support": "Online",
        "Includes": "Unlimited Repairs for Accidental Damage",
        "Minimum Qualifying Item Price": "1",
        "Maximum Qualifying Item Price": "3000",
        "Service plan type": "AppleCare+",
        "Number of years protected": "2 Years"
      },
      "dpci": "262-05-2427",
      "upc": "",
      "in_stock": true
    },
    {
      "tcin": "1012000071",
      "title": "Vena For Apple Airpods 5 Case Cover, Airpods 4 Case Cover with Lock & Phone Stand Compatible with AirPods Case 4th Gen Wireless Charging, Clear Black",
      "brand": "Vena",
      "url": "https://www.target.com/p/vena-for-airpods-4-case-cover-tpu-with-auto-open-lock-compatible-with-apple-airpods-case-4th-generation-airpods-gen-4-case-clear-black/-/A-1012000071",
      "price": {
        "formatted_current_price": "$12.99",
        "formatted_comparison_price": "$17.32",
        "current_retail": 12.99,
        "reg_retail": 17.32,
        "price_type": "sale",
        "currency": "USD",
        "on_sale": true
      },
      "rating": 4.2,
      "reviews_count": 5,
      "image": "https://target.scene7.com/is/image/Target/GUEST_59c2f0e9-7b45-4cee-88eb-8716aa12b059",
      "badges": [],
      "bullet_descriptions": [
        "Model Compatibility: Apple AirPods 5, Apple AirPods 5 with Wireless Charging Case, Apple AirPods 4, Apple AirPods 4 with Active Noise Cancellation",
        "Dimensions (Overall): 1.17 inches (H) x 2.4 inches (W) x 2.07 inches (D)",
        "Weight: .06 pounds",
        "Electronics Features: Lightweight Design, Wireless Charging",
        "Compatible With: Apple AirPods 5, Apple AirPods 5 with Wireless Charging Case, Apple AirPods 4, Apple AirPods 4 with Active Noise Cancellation"
      ],
      "specifications": {
        "Model Compatibility": "Apple AirPods 5, Apple AirPods 5 with Wireless Charging Case, Apple AirPods 4, Apple AirPods 4 with Active Noise Cancellation",
        "Dimensions (Overall)": "1.17 inches (H) x 2.4 inches (W) x 2.07 inches (D)",
        "Weight": ".06 pounds",
        "Electronics Features": "Lightweight Design, Wireless Charging",
        "Compatible With": "Apple AirPods 5, Apple AirPods 5 with Wireless Charging Case, Apple AirPods 4, Apple AirPods 4 with Active Noise Cancellation",
        "Package Quantity": "1",
        "Battery": "No Battery Used",
        "Warranty": "Lifetime Limited Warranty. To obtain a copy of the manufacturer's or supplier's warranty for this item prior to purchasing the item, please call Target Guest Services at 1-800-591-3869"
      },
      "dpci": "",
      "upc": "",
      "in_stock": true
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Target Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/target/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "airpods"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
