# Home Depot Product Details API: Python example

Get maximum detailed product data from a HomeDepot.com product URL using deep Apollo state and schema parsing.

A working Python example for the DataGuru **Home Depot Product Details API**, a Home Depot scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/homedepot-product-details/
- Documentation: https://dataguru.cc/documentation/homedepot-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/homedepot/products/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Full Home Depot product URL (e.g. https://www.homedepot.com/p/.../322138483). |

## Response

Top-level fields: `item_id`, `title`, `brand`, `model_number`, `store_sku_number`, `url`, `categories`, `price`, `rating`, `qa_stats`, `availability`, `description`, `highlights`, `bullet_descriptions`, `key_features`, `specifications`, `specifications_detailed`, `images`, `video`, `badges`, `manuals_and_guides`, `collection`, `return_policy`, `product_department`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "item_id": "204279858",
  "title": "20V MAX Cordless 1/2 in. Drill/Driver, (2) 20V 1.3Ah Batteries, Charger and Bag",
  "brand": "DEWALT",
  "model_number": "DCD771C2",
  "store_sku_number": "1000014677",
  "url": "https://www.homedepot.com/p/DEWALT-20V-MAX-Cordless-1-2-in-Drill-Driver-2-20V-1-3Ah-Batteries-Charger-and-Bag-DCD771C2/204279858",
  "categories": [
    "Tools",
    "Power Tools",
    "Drills",
    "Power Drills"
  ],
  "price": {
    "current_price": 129.0,
    "original_price": 179.0,
    "dollar_off": 50,
    "percentage_off": 28,
    "savings_center": "Special Buys",
    "unit_of_measure": "each",
    "currency": "USD",
    "price_valid_until": "01/31/2027"
  },
  "rating": {
    "average_rating": 4.62,
    "total_reviews": 11469
  },
  "qa_stats": {
    "total_questions": 736
  },
  "availability": {
    "in_stock": true,
    "buyable": true,
    "quantity_limit": 5
  },
  "description": "Complete jobs in tight spots with the lightweight 20V MAX compact drill/driver. 20V MAX cordless drill driver kit delivers compact performance for drilling and fastening in tight spaces, overhead applications, and everyday jobsite tasks. Designed for portability and control, this lightweight tool helps users work comfortably while still providing the power and speed needed for a wide range of…",
  "highlights": [
    "Includes Drill Driver & Tool Bag",
    "(2) 20-Volt Batteries 1.3Ah & Charger",
    "Compatible w/ All (200+) DEWALT 20-Volt MAX Batteries & Chargers"
  ],
  "bullet_descriptions": [
    "Compact Performance - Lightweight design fits into tight areas",
    "Power for Everyday Applications - High-output motor delivers up to 300 unit watts out to help handle a wide range of drilling and fastening tasks",
    "Control Your Speed - Two-speed transmission supports drilling and fastening with settings of 0 to 450 and 0 to 1500 revolutions per minute",
    "Secure Bit Retention - 1/2 inch single-sleeve ratcheting chuck provides tight bit gripping strength",
    "Work More Comfortably - Ergonomic handle is designed to help improve comfort and control during extended use"
  ],
  "key_features": {
    "Battery Voltage (V)": "20V",
    "Chuck Size (In.)": "1/2 In.",
    "Cordless/Corded": "Cordless",
    "Motor Type": "Brushed",
    "Included": "Charger",
    "Battery Amp Hours": "1.3 Ah",
    "Chuck Type": "Keyless"
  },
  "specifications": {
    "Battery Amp Hours": "1.3 Ah",
    "Battery Power Type": "Lithium Ion",
    "Battery Voltage (V)": "20V",
    "Battery/Charger": "2 Batteries & Charger Included",
    "Charger Included": "Charger Included",
    "Chuck Size (In.)": "1/2 In.",
    "Chuck Type": "Keyless",
    "Cordless Tool Type": "Drill/Driver",
    "Cordless/Corded": "Cordless",
    "Included": "Battery Included,Charger,Tool Bag",
    "Maximum Speed (RPM)": "1500 RPM",
    "Motor Type": "Brushed",
    "Number of Total Batteries Included": "2",
    "Power Tool Features": "Keyless Chuck,Variable Speed",
    "Product Weight (lb.)": "6.75 lb",
    "Returnable": "90-Day",
    "Tools Product Type": "Power Tool",
    "Torque (lb-in)": "0 In lbs",
    "Manufacturer Warranty": "3 Year Limited Warranty",
    "Product Depth (in.)": "13.875 in",
    "Product Height (in.)": "4.25 in",
    "Product Width (in.)": "9.875 in"
  },
  "specifications_detailed": [
    {
      "category": "Specifications",
      "name": "Battery Amp Hours",
      "value": "1.3 Ah"
    },
    {
      "category": "Specifications",
      "name": "Battery Power Type",
      "value": "Lithium Ion"
    },
    {
      "category": "Specifications",
      "name": "Battery Voltage (V)",
      "value": "20V"
    }
  ],
  "images": [
    "https://images.thdstatic.com/productImages/8ce58216-d57a-4e42-bd08-1981d630f6fe/svn/dewalt-power-drills-dcd771c2-64_1000.jpg",
    "https://images.thdstatic.com/productImages/26d5ac8e-18c5-4d42-bc9c-db5bc83a1c11/svn/dewalt-power-drills-dcd771c2-e1_1000.jpg",
    "https://images.thdstatic.com/productImages/31aa0c55-d497-443f-957a-d3e13370a604/svn/dewalt-power-drills-dcd771c2-40_1000.jpg",
    "https://images.thdstatic.com/productImages/fe0c9a1e-0d77-4422-a706-b5c0d5a12c8d/svn/dewalt-power-drills-dcd771c2-a0_1000.jpg",
    "https://images.thdstatic.com/productImages/8e0f0bbc-1508-4773-995c-8ea601f9aedc/svn/dewalt-power-drills-dcd771c2-1d_1000.jpg"
  ],
  "video": {
    "name": "DEWALT 20V MAX Cordless 1/2 in. Drill/Driver, (2) 20V 1.3Ah Batteries, Charger and Bag DCD771C2",
    "description": "Informational Video",
    "thumbnail_url": "https://cf-images.us-east-1.prod.boltdns.net/v1/jit/1834613806001/ddb81683-f625-4770-bd63-7a213bf65ecd/main/160x90/12s522ms/match/image.jpg?pubId=66036796001",
    "content_url": "https://fastly-signed-us-east-1-prod.brightcovecdn.com/media/v1/pmp4/static/clear/1834613806001/ddb81683-f625-4770-bd63-7a213bf65ecd/07b0d069-e282-4d47-9592-6a61fb008644/main.mp4?fastly_token=NmI0NjI5ODFfNzdiMDE1NWNkN2VkMDA4MjdiYjFkMGU0NzI4MDYzNDZiMDM3ZmM1Yjg4OTU1ZTliN2ZhYTMxMjRmMjY4YjgzMl8vL2Zhc3RseS1zaWduZWQtdXMtZWFzdC0xLXByb2QuYnJpZ2h0Y292ZWNkbi5jb20vbWVkaWEvdjEvcG1wNC9zdGF0aWMvY2xlYXIvMTgzNDYxMzgwNjAwMS9kZGI4MTY4My1mNjI1LTQ3NzAtYmQ2My03YTIxM2JmNjVlY2QvMDdiMGQwNjktZTI4Mi00ZDQ3LTk1OTItNmE2MWZiMDA4NjQ0L21haW4ubXA0&pubid=66036796001"
  },
  "badges": [
    {
      "name": "top rated",
      "label": "Top Rated"
    },
    {
      "name": "Event Badge",
      "label": "Tool Savings"
    }
  ],
  "manuals_and_guides": [
    {
      "name": "SDS",
      "url": "https://images.thdstatic.com/catalog/pdfImages/1c/1cf97a51-54cb-47ca-94eb-1403e3ce78b4.pdf"
    },
    {
      "name": "Warranty",
      "url": "https://images.thdstatic.com/catalog/pdfImages/d8/d8b6a249-15c1-4683-b329-540f25f1babb.pdf"
    },
    {
      "name": "Use and Care Manual",
      "url": "https://images.thdstatic.com/catalog/pdfImages/45/45efd82f-7610-4736-98e1-cfb1086f0669.pdf"
    }
  ],
  "collection": {
    "name": "DEWALT Garage Collection",
    "collection_id": "Family-311372814",
    "url": "https://www.homedepot.com/collection/Hardware/DEWALT-Garage-Collection/Family-311372814?omsid=204279858"
  },
  "return_policy": {
    "returnable": "90-Day",
    "return_days": 90
  },
  "product_department": "25",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Home Depot Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/homedepot/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.homedepot.com/p/DEWALT-20V-MAX-Cordless-1-2-in-Drill-Driver-2-20V-1-3Ah-Batteries-Charger-and-Bag-DCD771C2/204279858"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
