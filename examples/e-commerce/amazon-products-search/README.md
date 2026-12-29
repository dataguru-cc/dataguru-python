# Amazon Product Details API: Python example

Get product details from an Amazon product URL, including price, availability, ratings, reviews, images and seller.

A working Python example for the DataGuru **Amazon Product Details API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-products-search/
- Documentation: https://dataguru.cc/documentation/amazon-products-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/products/search`
- Price: $0.003 per successful request ($3.00 per 1,000). New accounts get $1.00 of free credit.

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
  "title": "Logitech G305 Lightspeed Wireless Gaming Mouse, Hero 12K Sensor - Black",
  "main_title": "Logitech G305 Lightspeed Wireless Gaming Mouse, Hero 12K Sensor - Black",
  "location": "Losangeles 90001",
  "search_filter": "All",
  "product_information": {
    "Connectivity Technology": "Bluetooth",
    "Additional Features": "gaming mouse wireless optical usb programmable lightweight dpi sensor,, laptop pc bluetooth gamer buttons travel compact battery powered accessories hardware office mechanical macro ergonomic cordless desktop rechargeable quiet logitech gaming mouse logitech wireless mouse",
    "Movement Detection": "Optical",
    "Button Quantity": "6",
    "Hand Orientation": "Ambidextrous",
    "Compatible Devices": "Laptop, Personal Computer",
    "Operating System": "Microsoft Windows",
    "Battery Average Life": "250 hours",
    "Number of Batteries": "1 AA batteries required. (included)",
    "Hardware Platform": "PC/Mac",
    "Power Source": "Battery Powered",
    "Mouse Maximum Sensitivity": "12000 dots_per_inch",
    "Minimum Required Operating System Version": "Windows 10",
    "Range": "1.0 meters",
    "Color": "Black",
    "Style Name": "Classic",
    "Pattern": "Mouse",
    "Theme": "Gaming",
    "Enclosure Material": "Plastic",
    "Brand": "Logitech G",
    "Model Name": "G305 Mouse",
    "Antenna Location": "Mouse",
    "Model Number": "910-005280",
    "Included Components": "mouse, user guide",
    "Manufacturer": "Logitech",
    "UPC": "097855137692",
    "Global Trade Identification Number": "00097855137692",
    "Item Type Name": "Logitech 910-005280 G305 LIGHTSPEED Wireless Gaming Mouse, Black",
    "Mfr Part Number": "910-005280",
    "Warranty Description": "Manufacturer’s warranty can be requested from customer service.",
    "Best Sellers Rank": "#8 in Video Games ( See Top 100 in Video Games ) #1 in PC Gaming Mice #1 in Mac Gaming Mice",
    "ASIN": "B07CMS5Q6P",
    "Customer Reviews": "4.6 4.6 out of 5 stars (41,132) 4.6 out of 5 stars",
    "Item Weight": "3.36 ounces",
    "Item Dimensions L x W": "4.59\"L x 2.45\"W",
    "Unit Count": "1 Count"
  },
  "parent_asin": "B0HTMMKF37",
  "brand": "Logitech G",
  "brand_url": "/stores/LogitechG/page/0F4BFDF6-CD4A-4A8C-83A2-3104165D740C?lp_asin=B07CMS5Q6P&ref_=ast_bln&store_ref=bl_ast_dp_brandlogo_sto",
  "price": "$26.99 with 33 percent savings",
  "price_symbol": "$",
  "median_price": "$39.99",
  "median_price_savings_percentage": "-33%",
  "is_prime_exclusive": false,
  "is_frequently_returned": false,
  "is_amazon_choice": false,
  "number_of_people_bought": "10K+ bought in past month",
  "shipping_info": "FREE delivery Sunday, December 20",
  "delivery": [
    "FREE delivery Sunday, December 20"
  ],
  "availability_status": "In Stock",
  "unqualified_buy_box": false,
  "aplus": true,
  "previous_price": "$39.99",
  "is_coupon_exists": false,
  "main_image": "https://m.media-amazon.com/images/I/51sg9BLSMTL._AC_SL1500_.jpg",
  "images_of_specified_asin": [
    "https://m.media-amazon.com/images/I/51sg9BLSMTL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/6112vf8qlzL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71DLkBYoxpL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71uI248mm2L._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71WTrPoNVbL._AC_SL1500_.jpg"
  ],
  "images": [
    "https://m.media-amazon.com/images/I/51sg9BLSMTL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/6112vf8qlzL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71DLkBYoxpL._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71uI248mm2L._AC_SL1500_.jpg",
    "https://m.media-amazon.com/images/I/71WTrPoNVbL._AC_SL1500_.jpg"
  ],
  "number_of_videos": 0,
  "media_block": [
    "https://m.media-amazon.com/images/I/31zy93Vq31L._AC_US40_.jpg",
    "https://m.media-amazon.com/images/I/41VMDnekRYL._AC_US40_.jpg",
    "https://m.media-amazon.com/images/I/41nEOiMktJL._AC_US40_.jpg",
    "https://m.media-amazon.com/images/I/41jhuDOzB6L._AC_US40_.jpg",
    "https://m.media-amazon.com/images/I/416DZbMWLWL._AC_US40_.jpg"
  ],
  "average_rating": "4.64.6",
  "feature_bullets": [
    "Ultra-fast LIGHTSPEED wireless technology in this wireless mouse gives you a lag-free gaming experience, delivering incredible responsiveness and reliability with 1 ms report rate for competition-level performance",
    "G305 wireless computer mouse boasts an incredible 250 hours of continuous gameplay on just 1 AA battery; switch to Endurance mode via Logitech G HUB software and extend battery life up to 9 months",
    "The durable, compact design with built-in nano receiver storage makes G305 not just a great portable desktop mouse, but also a great laptop travel companion and gaming wireless mouse. Use with a gaming laptop and play anywhere",
    "The next-generation optical HERO sensor in this gaming mouse delivers incredible performance and up to 10x the power efficiency over previous generations, with 400 IPS precision and up to 12,000 DPI sensitivity",
    "Wireless does not have to mean heavy. This gaming mouse provides high maneuverability, coming in at only 3.4 oz, thanks to an efficient, lightweight mechanical design and ultra-efficient battery usage"
  ],
  "total_reviews": "41132",
  "customization_options": {
    "color": [
      {
        "is_selected": false,
        "value": "Black",
        "asin": "B07CMS5Q6P"
      },
      {
        "is_selected": false,
        "value": "White (Pack of 1)",
        "asin": "B07CMS5Q6N"
      }
    ],
    "size": [],
    "style": []
  },
  "merchant_info": "Amazon.com",
  "sold_by": "Amazon.com",
  "purchase_options": {
    "single_offer": {
      "price": "$26.99 with 33 percent savings",
      "extracted_price": 26.99,
      "delivery": [
        "FREE delivery Sunday, December 20"
      ],
      "stock": "In Stock",
      "features": {
        "sold_by": {
          "text": "Amazon.com",
          "details": {
            "heading": "Shipper / Seller",
            "content": "Amazon.com"
          }
        },
        "returns": {
          "text": "FREE 15-day refund/replacement",
          "details": {
            "heading": "Returns"
          }
        }
      }
    }
  },
  "ratings_distribution": [],
  "customer_reviews": [],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Product Details",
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
