# Wayfair Product Details API: Python example

Get product details from a Wayfair.com product URL, including price, ratings, specifications, dimensions, images and availability.

A working Python example for the DataGuru **Wayfair Product Details API**, a Wayfair scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/wayfair-product-details/
- Documentation: https://dataguru.cc/documentation/wayfair-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/wayfair/products/details`
- Price: $0.0032 per successful request ($3.20 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Full Wayfair product URL (e.g. https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html). |

## Response

Top-level fields: `product_id`, `title`, `brand`, `collection`, `url`, `part_number`, `description`, `features`, `price`, `rating`, `availability`, `selected_options`, `images`, `categories`, `dimensions`, `specifications`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "W110562316",
  "title": "Oliver 3-Person Sofa",
  "brand": "Ebern Designs",
  "collection": "Oliver",
  "url": "https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-3-person-sofa-w110562316.html",
  "part_number": null,
  "description": "This three-seat sofa is sized for apartment and condo living rooms, home offices, and guest rooms, with a footprint that leaves walking space around it. It's crafted with a solid and engineered wood frame, while its base features a mix of wood and metal for support. Seat cushions use high-density foam with a medium-firm, supportive feel that holds its shape during daily use. The cushions are…",
  "features": [
    "Square arms frame the seating area for a tailored look",
    "Loose back cushions allow for easy fluffing and adjustments",
    "Multiple cushion seats create distinct seating spaces across the frame",
    "High-density foam cushioning provides support while relaxing",
    "Spot clean with a dry cloth or solvent-based cleaner"
  ],
  "price": {
    "current_price": 479.99,
    "regular_price": 699.99,
    "discount": "31% Off",
    "currency": "USD"
  },
  "rating": {
    "average_rating": 4.4,
    "review_count": 2706
  },
  "availability": {
    "in_stock": true,
    "status": "IN_STOCK",
    "message": "604 Left in Stock",
    "delivery": "FREE 3-Day Delivery",
    "delivery_estimate": "Get it by Fri, Dec 18"
  },
  "selected_options": [
    "Gray Polyester"
  ],
  "images": [
    "https://assets.wfcdn.com/im/98493380/resize-h1200-w1200%5Ecompr-r85/2733/273390357/Oliver+3-Person+Sofa-880809770.jpg",
    "https://assets.wfcdn.com/im/19005758/resize-h1200-w1200%5Ecompr-r85/3900/390010907/Oliver+3-Person+Sofa-880809770.jpg",
    "https://assets.wfcdn.com/im/12242076/resize-h96-w96%5Ecompr-r65/2830/283078829/Oliver+3-Person+Sofa-880809770.jpg",
    "https://assets.wfcdn.com/im/76756818/resize-h96-w96%5Ecompr-r65/2830/283079196/Oliver+3-Person+Sofa-880809770.jpg",
    "https://assets.wfcdn.com/im/87388232/resize-h600-w600%5Ecompr-r85/3900/390010686/default_name.jpg"
  ],
  "categories": [
    "Furniture",
    "Living Room Furniture",
    "Sofas"
  ],
  "dimensions": {
    "Seat": "18.5'' H X 24.8'' W X 21.6'' D",
    "Overall Dimensions": "32.7'' H X 89'' W X 35'' D",
    "Back Height - Seat to Top of Back": "18'' H",
    "Overall Product Weight": "114.64 lb."
  },
  "specifications": {
    "warranty": {
      "Warranty": "Limited Warranty",
      "Warranty Length": "90 Days",
      "Commercial Warranty": "Yes",
      "Commercial Warranty Length": "90 Days"
    },
    "assembly": {
      "Assembly": "Partially Assembled - All Tools Included"
    },
    "details": {
      "Product Type": "Sofa",
      "Arm Type": "Square Arms",
      "Upholstery Color": "Gray",
      "Leg Color / Finish": "Black",
      "Upholstery Material": "Polyester",
      "Fill Material": "Foam",
      "Frame Material": "Solid + Manufactured Wood",
      "Leg Material": "Wood, Metal",
      "Overall Shape": "Standard",
      "Adjustability Features": "Removable",
      "Construction Features": "Multiple Cushion Seat, Loose Back",
      "Cushion Construction": "Foam",
      "General Features": "Breathable",
      "Removable Components": "Back Cushion, Cushion Cover",
      "Durability": "Scratch Resistant",
      "Seating Capacity": "3",
      "Weight Capacity": "700 lb.",
      "Imported Product": "Yes",
      "Imported": "Yes",
      "Wayfair Verified": "Yes"
    }
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Wayfair Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wayfair/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.wayfair.com/furniture/pdp/ebern-designs-oliver-upholstered-sofa-w110562316.html"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
