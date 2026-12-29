# Target Product Details API: Python example

Get product details from a Target.com product URL, including price, ratings, specifications, images and availability.

A working Python example for the DataGuru **Target Product Details API**, a Target scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/target-product-details/
- Documentation: https://dataguru.cc/documentation/target-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/target/products/details`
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
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Target product URL (e.g. https://www.target.com/p/.../-/A-93606140). |

## Response

Top-level fields: `tcin`, `dpci`, `upc`, `title`, `brand`, `url`, `breadcrumbs`, `category`, `price`, `rating`, `reviews`, `badges`, `description`, `specifications`, `wellness_attributes`, `images`, `videos`, `variants`, `protection_plans`, `promotions`, `shipping_and_returns`, `availability`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "tcin": "85978609",
  "dpci": "057-10-8384",
  "upc": "195950543698",
  "title": "Apple AirPods Pro 3 Wireless Earbuds with Active Noise Cancellation",
  "brand": {
    "name": "Apple",
    "id": "5y3ej",
    "canonical_url": "https://www.target.com/b/apple/-/N-5y3ej"
  },
  "url": "https://www.target.com/p/ap2022-true-wireless-bluetooth-headphones/-/A-85978609",
  "breadcrumbs": [
    "Target",
    "Electronics & Tech",
    "Headphones",
    "Earbuds",
    "Wireless Earbuds"
  ],
  "category": {
    "parent_category_id": "fxg7i",
    "name": "Wireless Earbuds",
    "breadcrumbs": [
      {
        "canonical_url": "/",
        "category_id": "root",
        "name": "target"
      },
      {
        "canonical_url": "/c/electronics/-/N-5xtg6",
        "category_id": "5xtg6",
        "name": "Electronics & Tech"
      }
    ]
  },
  "price": {
    "formatted_current_price": "$149.99",
    "formatted_comparison_price": "$249.99",
    "current_retail_min": 149.99,
    "current_retail_max": 249.99,
    "reg_retail": 249.99,
    "price_type": "sale",
    "currency": "USD",
    "on_sale": true
  },
  "rating": {
    "average": 3.95,
    "count": 2950,
    "distribution": {
      "rating1": 654,
      "rating2": 76,
      "rating3": 74,
      "rating4": 129,
      "rating5": 2017
    },
    "secondary_averages": [
      {
        "id": "display",
        "label": "display",
        "range": 5,
        "type": "RATING",
        "value": 4.19
      },
      {
        "id": "ease of use",
        "label": "ease of use",
        "range": 5,
        "type": "RATING",
        "value": 4.19
      }
    ]
  },
  "reviews": {
    "review_count": 1078,
    "recommended_count": 460,
    "not_recommended_count": 211,
    "recommended_percentage": 68,
    "guest_reviews_summary": "Guests describe these earbuds as a versatile companion for music, podcasts, calls, workouts, commuting, studying, and everyday listening. Reviews highlight customizable ear tips, immersive audio, noise control, Apple device integration, and a compact charging case. Experiences with fit, sound, battery life, and reliability vary, so guests may want to consider their ear shape and preferred…",
    "pros": [],
    "cons": [],
    "overall_sentiment": "mixed"
  },
  "badges": [
    "Rarely returned",
    "Bestseller",
    "Noise canceling;True wireless;USB-C"
  ],
  "description": {
    "headline": "Apple AirPods Pro 3 Wireless Earbuds with Active Noise Cancellation",
    "bullet_descriptions": [
      "Weight: .1 Pounds",
      "Product Model: Apple AirPods Pro 3",
      "Water Resistance: Sweat-Resistant",
      "Ear Cushion Material: Silicone",
      "Electronics Features: Live Translation, Volume Control, Wireless Charging, Adjustable Ear Buds"
    ],
    "soft_bullets": [
      "WORLD’S BEST IN-EAR ACTIVE NOISE CANCELLATION—Reduces up to 2x more unwanted noise than AirPods Pro 2 so you can stay fully immersed in the moment.¹",
      "BREAKTHROUGH AUDIO PERFORMANCE—Experience breathtaking, three-dimensional audio with AirPods Pro 3. A new acoustic architecture delivers transformed bass, detailed clarity so you can hear every instrument, and stunningly vivid vocals.",
      "HEART RATE SENSING—Built-in heart rate sensing lets you track your heart rate and calories burned for up to 50 different workout types.² With iPhone, you have access to the Move ring, step count, and the new Workout Buddy,⁶ powered by Apple Intelligence.⁷",
      "LIVE TRANSLATION—Communicate across languages using Live Translation,³ enabled by Apple Intelligence.⁷ EXTENDED BATTERY LIFE—Get up to 8 hours of listening time with Active Noise Cancellation on a single charge.⁸ Or up to 10 hours in Transparency using the Hearing Aid feature.⁹",
      "SECURE IN-EAR FIT—All-new ear tips, now in five sizes, provide a more secure, personalized fit and better audio performance across the board.⁴"
    ],
    "downstream_description": "AirPods Pro 3. Up to 2x more Active Noise Cancellation than AirPods Pro 2.¹ Now with heart rate sensing,² Live Translation,³ longer battery life,⁴ and advancements in hearing health.⁵ Redesigned for a more secure fit.⁴Legal¹Testing conducted by Apple in July 2025 using AirPods Pro 3 paired with iPhone 16 with prerelease AirPods firmware and iOS 26. Noise reduction was tested in accordance with…",
    "downstream_description_html": "AirPods Pro 3. Up to 2x more Active Noise Cancellation than AirPods Pro 2.¹ Now with heart rate sensing,² Live Translation,³ longer battery life,⁴ and advancements in hearing health.⁵ Redesigned for a more secure fit.⁴<br /><br />Legal<br />¹Testing conducted by Apple in July 2025 using AirPods Pro 3 paired with iPhone 16 with prerelease AirPods firmware and iOS 26. Noise reduction was tested in…"
  },
  "specifications": {
    "Weight": ".1 Pounds",
    "Product Model": "Apple AirPods Pro 3",
    "Water Resistance": "Sweat-Resistant",
    "Ear Cushion Material": "Silicone",
    "Electronics Features": "Live Translation, Volume Control, Wireless Charging, Adjustable Ear Buds",
    "Connection Type": "USB-C",
    "Wireless Technology": "Bluetooth",
    "Package Quantity": "1",
    "Model name": "AirPods Pro 3",
    "Noise Canceling": "Noise Canceling",
    "Microphone": "Built-In Microphone",
    "Wireless Type": "True Wireless",
    "Metrics Measured": "Heart Rate",
    "Battery": "1 Non-Universal Lithium Ion, Required, Installed",
    "Warranty": "1 Year Limited Warranty. To obtain a copy of the manufacturer's or supplier's warranty for this item prior to purchasing the item, please call Target Guest Services at 1-800-591-3869"
  },
  "wellness_attributes": [
    {
      "name": "Bluetooth",
      "description": "A technology that allows devices to communicate with each other without cables or wires",
      "badge_url": "https://target.scene7.com/is/image/Target/GUEST_9c3369a7-9e1c-4f62-becb-f0fb4cd9cd68"
    },
    {
      "name": "Noise Canceling",
      "description": "Reduces unwanted sounds using active noise control.",
      "badge_url": "https://target.scene7.com/is/image/Target/GUEST_97642833-da6d-4c8e-9860-d4a6cda62970"
    },
    {
      "name": "Built-In Microphone",
      "description": "Comes with a microphone that is used for recording",
      "badge_url": "https://target.scene7.com/is/image/Target/GUEST_69e6bc10-ff55-4e62-9c7d-737e2c21b3b1"
    }
  ],
  "images": {
    "primary_image": "https://target.scene7.com/is/image/Target/GUEST_d1b8c229-751b-430b-a0fb-521d7777a784",
    "alternate_images": [
      "https://target.scene7.com/is/image/Target/GUEST_112e8d78-a07c-4a8a-a841-85fc9ec74750",
      "https://target.scene7.com/is/image/Target/GUEST_f3a125f2-334a-4871-b713-054555de7b1c",
      "https://target.scene7.com/is/image/Target/GUEST_1e10dacb-0d59-4b16-a0eb-563db99c6296",
      "https://target.scene7.com/is/image/Target/GUEST_24793365-6060-45b1-a188-f871585a1356",
      "https://target.scene7.com/is/image/Target/GUEST_77209af3-fde3-4d42-bd11-ddb36f624924"
    ],
    "all_images": [
      "https://target.scene7.com/is/image/Target/GUEST_d1b8c229-751b-430b-a0fb-521d7777a784",
      "https://target.scene7.com/is/image/Target/GUEST_112e8d78-a07c-4a8a-a841-85fc9ec74750",
      "https://target.scene7.com/is/image/Target/GUEST_f3a125f2-334a-4871-b713-054555de7b1c",
      "https://target.scene7.com/is/image/Target/GUEST_1e10dacb-0d59-4b16-a0eb-563db99c6296",
      "https://target.scene7.com/is/image/Target/GUEST_24793365-6060-45b1-a188-f871585a1356"
    ]
  },
  "videos": [
    {
      "video_title": "AC+ for Headphones (2025)",
      "video_url": "https://target.scene7.com/is/content/Target/GUEST_7ef6e6d3-ed28-4804-b70e-3f5925e35efd",
      "thumbnail_url": "https://target.scene7.com/is/image/Target/GUEST_7ef6e6d3-ed28-4804-b70e-3f5925e35efd",
      "duration": "42s",
      "mime_type": "video/mp4",
      "captions": [
        "https://target.scene7.com/is/content/Target/GUEST_678f8b29-6e53-457c-868f-3ca44db06cae"
      ]
    },
    {
      "video_title": "AC+ for AirPods Sept 2025",
      "video_url": "https://target.scene7.com/is/content/Target/GUEST_2ecb556a-1e75-44e6-8641-86141c8a1507",
      "thumbnail_url": "https://target.scene7.com/is/image/Target/GUEST_2ecb556a-1e75-44e6-8641-86141c8a1507",
      "duration": "44s",
      "mime_type": "video/mp4",
      "captions": [
        "https://target.scene7.com/is/content/Target/GUEST_52426522-bbd0-45dd-ba71-777a311e7899"
      ]
    }
  ],
  "variants": {
    "children_count": 0,
    "children": [],
    "variation_hierarchy": []
  },
  "protection_plans": [],
  "promotions": [
    {
      "promotion_id": "128784202",
      "description": "Apple AirPods Pro 3 Wireless Earbuds with ANC",
      "promotion_class": "No Discount",
      "channel": "online_and_store",
      "circle_offer": false
    },
    {
      "promotion_id": "584387474",
      "description": "Get the AirPods Pro 3 starting at $24/mo.",
      "promotion_class": "No Discount",
      "channel": "online_and_store",
      "circle_offer": false
    }
  ],
  "shipping_and_returns": {
    "return_policy_message": "This item must be returned within 14 days of the date it was purchased in store, delivered to the guest, delivered by a Shipt shopper, or picked up by the guest.",
    "return_policy_url": "https://www.target.com/help/articles/returns-exchanges/returns",
    "cart_add_on_threshold": 35.0,
    "handling": {
      "import_designation_description": "Imported"
    }
  },
  "availability": {
    "in_stock": true,
    "is_limited_time_offer": false,
    "fast_selling": false
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Target Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/target/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.target.com/p/apple-airpods-5-wireless-earbuds-with-active-noise-cancellation-and-wireless-charging-case/-/A-85978619"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
