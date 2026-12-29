# Alibaba Product Details API: Python example

Get product details from an Alibaba product URL, including quantity-based prices, minimum order, specifications, purchase options, images and supplier information.

A working Python example for the DataGuru **Alibaba Product Details API**, a Alibaba scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/alibaba-product-details/
- Documentation: https://dataguru.cc/documentation/alibaba-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/alibaba/products/details`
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
| `location` | string | no | Two-letter country code (default US). Prices and currency follow this country. |
| `product_url` | string | yes | Full Alibaba product URL (e.g. https://www.alibaba.com/product-detail/Wireless-Headphones_1601749124707.html). |

## Response

Top-level fields: `product_id`, `title`, `url`, `brand`, `price`, `min_order`, `rating`, `images`, `videos`, `options`, `specifications`, `categories`, `ships_from`, `supplier`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1601984906560",
  "title": "Fast Delivery Over Ear Stable Connection 5.3 Trucker Headset 30M Wireless Range Single Ear Headset with Windproof Mic",
  "url": "https://www.alibaba.com/product-detail/Fast-Delivery-Over-Ear-Stable-Connection_1601984906560.html",
  "brand": null,
  "price": {
    "min_price": 12.99,
    "max_price": 14.99,
    "formatted_price": "$12.99-14.99",
    "currency": "USD",
    "unit": "piece",
    "tiers": [
      {
        "min_quantity": 1000,
        "max_quantity": 4999,
        "price": 14.99,
        "formatted_price": "$14.99"
      },
      {
        "min_quantity": 5000,
        "max_quantity": 9999,
        "price": 13.99,
        "formatted_price": "$13.99"
      }
    ]
  },
  "min_order": "1000 pieces",
  "rating": {
    "average_rating": null,
    "review_count": 0
  },
  "images": [
    "https://sc04.alicdn.com/kf/H9e748416e6724263a65d6fd5c8d333d8j.png",
    "https://sc04.alicdn.com/kf/Hb1d3b3490f31449196d367ea1b6d63e7B.jpg",
    "https://sc04.alicdn.com/kf/H1fadf71f9f6842729a40f60116fcbacbV.jpg",
    "https://sc04.alicdn.com/kf/Hcf2b99501cb94affa4a2890ee5c7a57co.jpg",
    "https://sc04.alicdn.com/kf/Hfcc704296cca441fa72978310a79b463C.jpg"
  ],
  "videos": [
    "https://gv.videocdn.alibaba.com/icbu_vod_video/video_target/gva1-f34931d3-a1ac22a4-a134933e-0c37/trans/aidc/4spey8-h264-hd.mp4?bizCode=icbu_vod_video"
  ],
  "options": {
    "Color": [
      "Black"
    ],
    "Model Number": [
      "M55"
    ]
  },
  "specifications": {
    "BT wireless": "Bluetooth v5.3",
    "Estimated Battery Life": "more than 20 hours",
    "Noise Cancelling": "Environmental Noise Cancellation (ENC)",
    "Touch Screen": "No",
    "Brand Name": "New bee",
    "Place of Origin": "Guangdong, China",
    "Battery Capacity(mAh)": "200-500mah",
    "Battery Charging Time": "1-3 hours",
    "Battery Indicator": "LED",
    "Charging Interface Type": "Type-C",
    "Chipset": "Others",
    "Codecs": "AAC",
    "Control Method": "Button Control",
    "Game atmosphere light": "No Light",
    "Headphone Form Factor": "Over Ear",
    "Material": "Metal, Plastic, Leather",
    "Private Mold": "Yes",
    "Sound Quality": "Stereo",
    "Speaker Size": "36mm",
    "Speaker Type": "Other",
    "Volume Control": "Yes",
    "Waterproof Standard": "IPX-4",
    "Wireless delay time": "less than 30 ms",
    "Audio driver type": "Dynamic",
    "Product name": "New Bee M55 over ear truck drivers headset for cell phones",
    "BT Version": "V5.3 Version",
    "Driver": "36mm",
    "Impedance": "30Ω ±15%",
    "Microphone": "Unidirectional, -40±2dB",
    "Talk Time": "85h",
    "Music Playback Time": "80h",
    "Standby Time (Powered Off)": "180 days",
    "Charging Time": "2 Hours",
    "Battery capacity": "500mAh/3.7V"
  },
  "categories": [
    "Consumer Electronics",
    "Earphone & Headphone & Accessories",
    "TWS Earphones & Headphones",
    "Noise Cancelling TWS Earphones & Headphones"
  ],
  "ships_from": "CN",
  "supplier": {
    "name": "Shenzhen Link Dream Electronics Co., Ltd.",
    "url": "https://linkdream.en.alibaba.com/company_profile.html",
    "country": "CN",
    "business_type": "Manufacturer,Trading Company",
    "years_on_platform": "14 yrs",
    "employees": "51-100",
    "response_time": "≤3h",
    "on_time_delivery_rate": "100.0%",
    "average_rating": 4.9,
    "review_count": 1205
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Alibaba Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/alibaba/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.alibaba.com/product-detail/Us-Warehouse-Direct-Sales-Noise-Cancelling_1602004873313.html"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
