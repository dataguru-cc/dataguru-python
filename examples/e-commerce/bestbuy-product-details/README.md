# Best Buy Product Details API: Python example

Get product details from a BestBuy.com product URL, including price, ratings, specifications, images and availability.

A working Python example for the DataGuru **Best Buy Product Details API**, a Best Buy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/bestbuy-product-details/
- Documentation: https://dataguru.cc/documentation/bestbuy-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/bestbuy/products/details`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Best Buy product URL (e.g. https://www.bestbuy.com/site/hp-14-laptop.../6667483.p?skuId=6667483). |

## Response

Top-level fields: `sku`, `title`, `brand`, `model_number`, `upc`, `url`, `categories`, `price`, `rating`, `qa_stats`, `availability`, `description`, `bullet_descriptions`, `specifications`, `specifications_detailed`, `images`, `variants`, `badges`, `seller`, `return_policy_url`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "sku": "10190062",
  "title": "Apple - AirPods 4 - White",
  "brand": "Apple",
  "model_number": "MXP63LL/A",
  "upc": "195949688522",
  "url": "https://www.bestbuy.com/product/apple-airpods-4-white/JJGCQ83JQ5",
  "categories": [
    "Headphones",
    "Earbud & In-Ear Headphones"
  ],
  "price": {
    "current_price": 114.99,
    "regular_price": 155.0,
    "savings": 40.01,
    "savings_percentage": 25.0,
    "currency": "USD",
    "open_box_options": []
  },
  "rating": {
    "average_rating": 4.7,
    "review_count": 11720,
    "review_summary": null
  },
  "qa_stats": {
    "answered_questions": 82
  },
  "availability": {
    "in_stock": true,
    "status": "InStock"
  },
  "description": "AirPods 4-a totally transformed audio experience with Voice Isolation, Siri Interactions, and Personalized Spatial Audio. Featuring an updated fit for all-day comfort.",
  "bullet_descriptions": [],
  "specifications": {
    "Key Specs": {
      "Noise Cancelling (Active)": "false",
      "Connection Type": "Wireless",
      "Wireless Connectivity": "Bluetooth",
      "True Wireless": "true",
      "Water Resistant": "true",
      "Built-In Microphone": "true",
      "Carrying Case": "true",
      "Headphone Fit": "In-Ear",
      "Battery Life": "5 hours",
      "Works With": "Apple Home"
    },
    "General": {
      "Brand": "Apple",
      "Model Number": "MXP63LL/A",
      "Product Name": "AirPods 4",
      "Color": "White",
      "Series": "AirPods 4"
    },
    "Audio": {
      "Noise Cancelling (Active)": "false",
      "Sound Isolating": "true"
    },
    "Connectivity": {
      "Connection Type": "Wireless",
      "Wireless Connectivity": "Bluetooth",
      "True Wireless": "true",
      "Bluetooth Version": "5.3"
    },
    "Features": {
      "Water Resistant": "true",
      "Built-In Microphone": "true",
      "Carrying Case": "true",
      "Controls": "Call, Mute, Voice assistant"
    },
    "Design": {
      "Headphone Fit": "In-Ear",
      "Style": "General use"
    },
    "Power": {
      "Rechargeable": "true",
      "Battery Life": "5 hours",
      "Charging Accessory Included": "Case",
      "Battery Life Provided by Charging Case": "30 hours",
      "Charging Interface(s)": "USB-C"
    },
    "Compatibility": {
      "Works With": "Apple Home"
    },
    "Dimensions": {
      "Product Height": "1.19 inches",
      "Product Width": "0.72 inches",
      "Product Length": "3.2 inches",
      "Product Weight": "0.009375 pounds"
    },
    "Warranty": {
      "Warranty - Parts": "1 year limited warrany",
      "Warranty - Labor": "1 year limited warranty"
    },
    "Other": {
      "UPC": "195949688522"
    }
  },
  "specifications_detailed": [
    {
      "category": "Key Specs",
      "name": "Wireless Connectivity",
      "value": "Bluetooth",
      "definition": "The manner in which a device sends data to another device over a short distance without the use of wires or cables."
    },
    {
      "category": "Key Specs",
      "name": "True Wireless",
      "value": "true",
      "definition": "These headphones not only lack wires between the device and headphones, they also lack wires between the headphones themselves. (true wireless is really only possible with in-ear headphones)"
    },
    {
      "category": "Key Specs",
      "name": "Water Resistant",
      "value": "true",
      "definition": "Resists some degree of water penetration."
    }
  ],
  "images": [
    "https://pisces.bbystatic.com/image2/BestBuy_US/images/products/ed0cfc76-5b94-4e84-af82-a3cc7cff60e4.jpg"
  ],
  "variants": [],
  "badges": [
    "Top Rated",
    "Trending Deal"
  ],
  "seller": {
    "name": "UNITED TECHNOLOGY",
    "type": "3P"
  },
  "return_policy_url": "https://www.bestbuy.com/site/help-topics/return-exchange-policy/pcmcat260800050014.c?id=pcmcat260800050014",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Best Buy Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/bestbuy/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.bestbuy.com/product/apple-airpods-4-white/JJGCQ83JQ5"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
