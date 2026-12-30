# Shopee Product Details API: Python example

Get detailed product data from a Shopee product URL, including title, description, all images, variations with stock status, attributes, specifications, ratings and seller location. Prices are not included because Shopee shows them only to logged-in shoppers, so the price fields are usually null.

A working Python example for the DataGuru **Shopee Product Details API**, a Shopee scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/shopee-product-details/
- Documentation: https://dataguru.cc/documentation/shopee-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/shopee/products/details`
- Price: $0.0021 per successful request ($2.10 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Full Shopee product URL (e.g. https://shopee.sg/product-name-i.12345678.9876543210). |
| `region` | string | no | Two-letter country/region code (default SG). |

## Response

Top-level fields: `item_id`, `shop_id`, `product_url`, `title`, `brand`, `model`, `description`, `highlights`, `pricing`, `rating`, `seller`, `shipping`, `availability`, `warranty`, `specifications`, `features`, `image`, `images`, `variation_options`, `variations`, `attributes`, `badges`, `region`, `domain`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "item_id": "12815045869",
  "shop_id": "520130789",
  "product_url": "https://shopee.sg/🔥ready-stock🔥-Wireless-Mouse-2.4Ghz-Receiver-Optical-Adjustable-Silent-led-usb-Rechargeable-for-Laptop-notebook-鼠标-i.520130789.12815045869",
  "title": "🔥ready stock🔥 Wireless Mouse 2.4Ghz Receiver Optical Adjustable Silent led usb Rechargeable for Laptop notebook 鼠标",
  "brand": null,
  "model": "2.4GHz/ 2.4GHz + Bluetooth",
  "description": "🎉 Welcome to our shop! 1️⃣ We are a local seller. 24 hours shipping, 1-2 days delivery! 2️⃣ All products are in stock, you can order directly. 3️⃣ Follow our shop for free vouchers! 4️⃣ Welcome distribution/resale/wholesale/agent! 📌 If you have any questions, please contact us. We will try our best to solve your problem. 💖 We hope you can have a pleasant shopping experience in our shop! 【𝙋𝙧𝙤𝙙𝙪𝙘𝙩…",
  "highlights": [
    "1 ★ Wireless receiver",
    "1 ★ USB charging cable",
    "🎉 Welcome to our shop! 1️⃣ We are a local seller",
    "24 hours shipping, 1-2 days delivery! 2️⃣ All products are in stock, you can order directly",
    "3️⃣ Follow our shop for free vouchers! 4️⃣ Welcome distribution/resale/wholesale/agent! 📌 If you have any questions, please contact us"
  ],
  "pricing": {
    "price": null,
    "original_price": null,
    "currency": "SGD",
    "currency_symbol": "$",
    "discount_percentage": 60,
    "discount_label": null
  },
  "rating": {
    "average_rating": 4.83
  },
  "seller": {
    "shop_id": "520130789",
    "location": "SG",
    "shop_url": "https://shopee.sg/shop/520130789"
  },
  "shipping": {
    "ships_from": "SG",
    "is_local_delivery": true,
    "is_free_shipping": false
  },
  "availability": {
    "is_in_stock": true,
    "status": "IN_STOCK"
  },
  "warranty": null,
  "specifications": {
    "Product name": "2.4G + Bluetooth wireless mouse",
    "Battery capacity": "500mAh",
    "Model": "2.4GHz/ 2.4GHz + Bluetooth",
    "Buttons": "4 buttons",
    "DPI value": "800-1200-1600",
    "Power supply mode": "rechargeable lithium battery",
    "Dimensions": "112x58x25mm",
    "Receiver": "ergonomic support for external receiver Working distance 10 meters",
    "Wireless carrier frequency": "2402MHz-2480MHz",
    "Wireless working channels": "16, automatic frequency hopping",
    "Key stroke": "0.8mm",
    "Keystroke force": "60-70±10g",
    "Key life times": "3 million times",
    "System requirements": "Windows2000/XP/Vista/Linux/7/ and MAC operating system 9: Brand switch, better click effect, improved use comfort, silent design of left and right buttons, quieter"
  },
  "features": [
    {
      "feature": "Engineering design",
      "benefit": "stylish appearance and comfortable feel"
    },
    {
      "feature": "Optical positioning",
      "benefit": "positioning is more accurate"
    },
    {
      "feature": "Smart mini receiver",
      "benefit": "automatic connection, no need for cumbersome code matching"
    }
  ],
  "image": "https://down-sg.img.susercontent.com/file/sg-11134207-7rdyf-lzsvvtriunqv7e",
  "images": [
    "https://down-sg.img.susercontent.com/file/sg-11134207-7rdyf-lzsvvtriunqv7e",
    "https://down-sg.img.susercontent.com/file/acf5991e0eab8ddefbf8b759be65cac0",
    "https://down-sg.img.susercontent.com/file/c57b2fe1f309b44fe6fe951cad7fad3a",
    "https://down-sg.img.susercontent.com/file/daf349cdeda1a8676799ac8dd369ebc3",
    "https://down-sg.img.susercontent.com/file/980f49af43e593da6f7028982ab575a8"
  ],
  "variation_options": [
    {
      "name": "Type",
      "values": [
        {
          "value": "2.4G+BT5.2 Back",
          "image": "https://down-sg.img.susercontent.com/file/sg-11134207-23020-cmoc8m9x81nv40"
        },
        {
          "value": "2.4G+BT5.2 Grey",
          "image": "https://down-sg.img.susercontent.com/file/sg-11134207-23020-dbkz6g6x81nve2"
        }
      ]
    }
  ],
  "variations": [
    {
      "variation_id": "267874649745",
      "name": "USB Keyboard Light",
      "options": {
        "Type": "USB Keyboard Light"
      },
      "in_stock": true,
      "image": "https://down-sg.img.susercontent.com/file/sg-11134201-825af-mrv31qp67htz54"
    },
    {
      "variation_id": "95001386040",
      "name": "Mousepad Grey",
      "options": {
        "Type": "Mousepad Grey"
      },
      "in_stock": true,
      "image": "https://down-sg.img.susercontent.com/file/777ba7065e6d18fcf06f3dc4a5d97b15"
    },
    {
      "variation_id": "95001386039",
      "name": "Mousepad Black",
      "options": {
        "Type": "Mousepad Black"
      },
      "in_stock": true,
      "image": "https://down-sg.img.susercontent.com/file/3bb2a3c4e0993335722bf31f276eb1ff"
    }
  ],
  "attributes": [
    {
      "name": "Connection Type",
      "value": "Wireless"
    },
    {
      "name": "Gaming Focused",
      "value": "No"
    },
    {
      "name": "Bundle Set",
      "value": "No"
    }
  ],
  "badges": [],
  "region": "SG",
  "domain": "shopee.sg",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Shopee Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shopee/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://shopee.sg/🔥ready-stock🔥-Wireless-Mouse-2.4Ghz-Receiver-Optical-Adjustable-Silent-led-usb-Rechargeable-for-Laptop-notebook-鼠标-i.520130789.12815045869"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
