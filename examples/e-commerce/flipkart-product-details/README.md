# Flipkart Product Details API: Python example

Get product details from a Flipkart product URL, including price and MRP, ratings with breakdown, specifications, images, seller, delivery and featured reviews.

A working Python example for the DataGuru **Flipkart Product Details API**, a Flipkart scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/flipkart-product-details/
- Documentation: https://dataguru.cc/documentation/flipkart-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/flipkart/products/details`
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
| `product_url` | string | yes | Full Flipkart product URL (e.g. https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK). |

## Response

Top-level fields: `product_id`, `listing_id`, `title`, `brand`, `url`, `category`, `price`, `rating`, `images`, `selected_options`, `specifications`, `availability`, `seller`, `delivery`, `return_policy`, `top_reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "MOBHQV9YCUG4ZQZK",
  "listing_id": "LSTMOBHQV9YCUG4ZQZKUTWGGY",
  "title": "Apple iPhone 17 (Black, 256 GB)",
  "brand": "APPLE",
  "url": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
  "category": "mobile",
  "price": {
    "current_price": 89100,
    "original_price": 99900,
    "discount_percent": 11,
    "currency": "INR"
  },
  "rating": {
    "average": 4.6,
    "rating_count": 53085,
    "review_count": 3638,
    "distribution": {
      "1": 2175,
      "2": 523,
      "3": 1419,
      "4": 7014,
      "5": 41954
    },
    "aspects": {
      "Camera": 4.7,
      "Battery": 4.3,
      "Display": 4.8,
      "Design": 4.7,
      "Performance": 4.7,
      "Build Quality": 4.7,
      "Value for Money": 4.4
    }
  },
  "images": [
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/2/p/o/-original-imahqvad9pbyujab.jpeg?q=70",
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/4/e/y/-original-imahqvadygyzsfr5.jpeg?q=70",
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/n/v/n/-original-imahqvadqh5zrrdr.jpeg?q=70",
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/d/x/q/-original-imahqvadkkaxhnv4.jpeg?q=70",
    "https://rukmini1.flixcart.com/image/1500/1500/xif0q/mobile/4/z/j/-original-imahqvadk3wyfgrk.jpeg?q=70"
  ],
  "selected_options": [
    {
      "name": "color",
      "value": "Black"
    },
    {
      "name": "storage & ram",
      "value": "256 GB"
    }
  ],
  "specifications": [
    {
      "section": "Other Details",
      "specs": {
        "Smartphone": "Yes",
        "Mobile Tracker": "Yes",
        "Social Networking Phone": "Yes",
        "Instant Message": "Yes",
        "Business Phone": "Yes",
        "Java Application": "No",
        "Removable Battery": "No",
        "JAVA Support": "No",
        "MMS": "Yes",
        "SMS": "Yes",
        "Keypad": "No",
        "Voice Input": "Yes",
        "Graphics PPI": "460 PPI",
        "Predictive Text Input": "Yes",
        "Sensors": "Face ID, Barometer, High Dynamic Range Gyro, High G Accelerometer, Proximity Sensor, Dual Ambient Light Sensors",
        "Supported Languages": "English (Australia, UK, US), Chinese (Simplified, Traditional, Traditional - Hong Kong), French (Canada, France), German, Italian, Japanese, Korean, Spanish (Latin America, Spain), Arabic, Bulgarian, Catalan, Croatian, Czech, Danish, Dutch, Finnish, Greek, Hebrew, Hindi, Hungarian, Indonesian, Kazakh, Malay, Norwegian, Polish, Portuguese (Brazil, Portugal), Romanian, Russian, Slovak, Swedish…",
        "Browser": "Safari",
        "Important Apps": "Apple Store, App Store, Books, Calculator, Calendar, Camera, Clips, Clock, Compass, Contacts, FaceTime, Files, Find My, Fitness, Freeform, GarageBand, Health, Home, iMovie, iTunes Store, KeyNote, Magnifier, Mail, Maps, Measure, Messages, Music, News, Notes, Numbers, Pages, Passwords, Phone, Photos, Podcasts, Reminders, Safari, Settings, Shortcuts, Stocks, Tips, Translate, TV, Voice Memos, Wallet…",
        "GPS Type": "GPS, GLONASS, GALILEO, QZSS, BEIDOU, NAVIC"
      }
    },
    {
      "section": "General",
      "specs": {
        "Brand": "Apple",
        "In The Box": "Handset, USB C Charge Cable (1m), Documentation",
        "Model Number": "MG6J4HN/A",
        "Model Name": "iPhone 17",
        "Color": "Black",
        "Browse Type": "Smartphones",
        "SIM Type": "Dual Sim",
        "Hybrid Sim Slot": "No",
        "Touchscreen": "Yes",
        "OTG Compatible": "No",
        "Quick Charging": "Yes",
        "Additional Content": "iOS 26",
        "Sound Enhancements": "Built-in Stereo Speaker",
        "Headset Present": "No",
        "Dolby Speakers": "Yes",
        "VR Compatible": "No",
        "Phablet": "No"
      }
    },
    {
      "section": "Connectivity Features",
      "specs": {
        "Network Type": "5G, 4G VOLTE, 4G, 3G, 2G",
        "Supported Networks": "5G, 4G VoLTE, 4G LTE, UMTS, GSM",
        "Internet Connectivity": "5G, 4G, 3G, Wi-Fi, EDGE",
        "3G": "Yes",
        "GPRS": "Yes",
        "Micro USB Port": "Yes",
        "Micro USB Version": "USB 2 (Type C)",
        "Mini USB Port": "No",
        "Bluetooth Support": "Yes",
        "Bluetooth Version": "v6.0",
        "Wi-Fi": "Yes",
        "Wi-Fi Hotspot": "Yes",
        "NFC": "Yes",
        "USB Tethering": "Yes",
        "TV Out": "Yes",
        "Infrared": "No",
        "USB Connectivity": "Yes",
        "EDGE": "Yes",
        "Map Support": "Yes",
        "GPS Support": "Yes"
      }
    }
  ],
  "availability": {
    "in_stock": true,
    "status": "IN_STOCK"
  },
  "seller": {
    "name": "GRAHGOODS RETAIL",
    "rating": 4.8,
    "id": "cefe51c4e5b94709"
  },
  "delivery": {
    "min_days": 3,
    "max_days": 3,
    "cash_on_delivery": true
  },
  "return_policy": "Returns are not permitted. We offer a 7 days replacement-only policy.",
  "top_reviews": [
    {
      "title": "Terrific",
      "rating": 5,
      "author": "Flipkart Customer",
      "date": "2025-11-15",
      "text": "Worth buy"
    },
    {
      "title": "Super!",
      "rating": 5,
      "author": "Varsha Chaudhary",
      "date": "2026-01-27",
      "text": "One of the best phone 👍"
    },
    {
      "title": "Highly recommended",
      "rating": 5,
      "author": "Yoga Narasimha",
      "date": "2026-06-10",
      "text": "I Purchased an Iphone 17 My Dream But After I purchased it I Lost My Iphone 17 just 2 days In Buss Stand, But I am Paying EMI On Flipkart I am Very Disappointed God Is Some Dream Taking 😫 , Please Everyone When Buying Iphone Please Careful,Any Buss Stand and Crowd Plases....."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Flipkart Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/flipkart/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
