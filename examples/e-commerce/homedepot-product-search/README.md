# Home Depot Product Search API: Python example

Search HomeDepot.com by keyword and get matching products with prices, ratings, review counts, images, inventory, and badges.

A working Python example for the DataGuru **Home Depot Product Search API**, a Home Depot scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/homedepot-product-search/
- Documentation: https://dataguru.cc/documentation/homedepot-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/homedepot/products/search`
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
| `limit` | integer | no | Maximum number of search results to return. Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "dewalt drill" |

## Response

Top-level fields: `query`, `total_results`, `total_found`, `returned_results`, `returned_count`, `bread_crumbs`, `related_searches`, `visual_navigation`, `products`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "dewalt drill",
  "total_results": 2612,
  "total_found": 2612,
  "returned_results": 24,
  "returned_count": 24,
  "bread_crumbs": [
    "Tools"
  ],
  "related_searches": [
    "dewalt hammer drill",
    "dewalt xr drill",
    "dewalt impact driver",
    "milwaukee drill",
    "dewalt impact"
  ],
  "visual_navigation": [
    {
      "label": "Power Tool Accessories",
      "url": "https://www.homedepot.com/b/Tools-Power-Tool-Accessories/N-5yc1vZc246/Ntk-elasticplus/Ntt-dewalt+drill?Ntx=mode+matchpartialmax&NCNI-5",
      "category_id": "562614"
    },
    {
      "label": "Power Tool Batteries",
      "url": "https://www.homedepot.com/b/Tools-Power-Tool-Batteries-Chargers-Power-Tool-Batteries/N-5yc1vZc809/Ntk-elasticplus/Ntt-dewalt+drill?Ntx=mode+matchpartialmax&NCNI-5",
      "category_id": "570249"
    },
    {
      "label": "Drills",
      "url": "https://www.homedepot.com/b/Tools-Power-Tools-Drills/N-5yc1vZc27f/Ntk-elasticplus/Ntt-dewalt+drill?Ntx=mode+matchpartialmax&NCNI-5",
      "category_id": "562731"
    }
  ],
  "products": [
    {
      "item_id": "322138372",
      "title": "Atomic 20V Lithium-Ion Cordless Compact 1/2 in. Drill/Driver Kit with 2.0Ah Battery and Charger",
      "brand": "DEWALT",
      "model_number": "DCD794D1",
      "store_sku_number": "1008373177",
      "url": "https://www.homedepot.com/p/DEWALT-Atomic-20V-Lithium-Ion-Cordless-Compact-1-2-in-Drill-Driver-Kit-with-2-0Ah-Battery-and-Charger-DCD794D1/322138372",
      "price": {
        "current_price": 99.0,
        "original_price": 179.0,
        "dollar_off": 80,
        "percentage_off": 45,
        "savings_center": "New Lower Prices",
        "unit_of_measure": "each",
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.73,
        "total_reviews": 6170
      },
      "primary_image": "https://images.thdstatic.com/productImages/043ec0c7-5003-4f12-ac48-2456c1cea28c/svn/dewalt-power-drills-dcd794d1-64_1000.jpg",
      "images": [
        "https://images.thdstatic.com/productImages/043ec0c7-5003-4f12-ac48-2456c1cea28c/svn/dewalt-power-drills-dcd794d1-64_1000.jpg",
        "https://images.thdstatic.com/productImages/ca20a559-9e56-4467-b907-2e07ab3342f3/svn/dewalt-power-drills-dcd794d1-e4_1000.jpg"
      ],
      "badges": [
        {
          "name": "bestseller",
          "label": "Best Seller"
        },
        {
          "name": "exclusive",
          "label": "Exclusive"
        }
      ],
      "categories": [
        "Tools",
        "Power Tools",
        "Drills",
        "Power Drills"
      ],
      "fulfillment": {
        "in_stock": true,
        "free_shipping": true,
        "pickup_available": true,
        "delivery_available": true,
        "store_quantity": 17,
        "online_quantity": 47
      },
      "collection": {
        "name": "DEWALT ATOMIC Compact 20-Volt Collection",
        "collection_id": "Family-309356054",
        "url": "https://www.homedepot.com/collection/Tools/DEWALT-ATOMIC-Compact-20-Volt-Collection/Family-309356054?omsid=322138372"
      },
      "returnable": "90-Day",
      "product_department": "Power Drills",
      "product_type": "MERCHANDISE"
    },
    {
      "item_id": "315994093",
      "title": "Atomic 20V Max Lithium-Ion Brushless Cordless Compact 1/4 in. Impact Driver Kit with 2.0Ah Battery and Charger",
      "brand": "DEWALT",
      "model_number": "DCF809D1",
      "store_sku_number": "1008340628",
      "url": "https://www.homedepot.com/p/DEWALT-Atomic-20V-Max-Lithium-Ion-Brushless-Cordless-Compact-1-4-in-Impact-Driver-Kit-with-2-0Ah-Battery-and-Charger-DCF809D1/315994093",
      "price": {
        "current_price": 99.0,
        "original_price": 179.0,
        "dollar_off": 80,
        "percentage_off": 45,
        "savings_center": "New Lower Prices",
        "unit_of_measure": "each",
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.71,
        "total_reviews": 909
      },
      "primary_image": "https://images.thdstatic.com/productImages/7da0c5af-60d9-414c-9afb-dcd90ae12425/svn/dewalt-impact-drivers-dcf809d1-64_1000.jpg",
      "images": [
        "https://images.thdstatic.com/productImages/7da0c5af-60d9-414c-9afb-dcd90ae12425/svn/dewalt-impact-drivers-dcf809d1-64_1000.jpg",
        "https://images.thdstatic.com/productImages/2f06204d-7159-48b9-ab02-11c7f2c36de7/svn/dewalt-impact-drivers-dcf809d1-e4_1000.jpg"
      ],
      "badges": [
        {
          "name": "bestseller",
          "label": "Best Seller"
        },
        {
          "name": "exclusive",
          "label": "Exclusive"
        }
      ],
      "categories": [
        "Tools",
        "Power Tools",
        "Drills",
        "Impact Drivers"
      ],
      "fulfillment": {
        "in_stock": true,
        "free_shipping": true,
        "pickup_available": true,
        "delivery_available": true,
        "store_quantity": 18,
        "online_quantity": 44
      },
      "collection": {
        "name": "DEWALT ATOMIC Compact 20-Volt Collection",
        "collection_id": "Family-309356054",
        "url": "https://www.homedepot.com/collection/Tools/DEWALT-ATOMIC-Compact-20-Volt-Collection/Family-309356054?omsid=315994093"
      },
      "returnable": "90-Day",
      "product_department": "Impact Drivers",
      "product_type": "MERCHANDISE"
    },
    {
      "item_id": "316251424",
      "title": "ATOMIC 20V MAX Cordless Brushless Ultra-Compact 5/8 in. SDS Plus Hammer Drill (Tool Only)",
      "brand": "DEWALT",
      "model_number": "DCH172B",
      "store_sku_number": "1006212962",
      "url": "https://www.homedepot.com/p/DEWALT-ATOMIC-20V-MAX-Cordless-Brushless-Ultra-Compact-5-8-in-SDS-Plus-Hammer-Drill-Tool-Only-DCH172B/316251424",
      "price": {
        "current_price": 219.0,
        "original_price": 219.0,
        "dollar_off": 0.0,
        "percentage_off": 0.0,
        "savings_center": "Buy One Get One",
        "unit_of_measure": "each",
        "currency": "USD"
      },
      "rating": {
        "average_rating": 4.48,
        "total_reviews": 721
      },
      "primary_image": "https://images.thdstatic.com/productImages/c374a9ab-250c-41a2-a5b8-1d5a84eab1d9/svn/dewalt-hammer-drills-dch172b-64_1000.jpg",
      "images": [
        "https://images.thdstatic.com/productImages/c374a9ab-250c-41a2-a5b8-1d5a84eab1d9/svn/dewalt-hammer-drills-dch172b-64_1000.jpg",
        "https://images.thdstatic.com/productImages/d2531393-b029-4ffa-8dcd-0d7209f4b0ca/svn/dewalt-hammer-drills-dch172b-e4_1000.jpg"
      ],
      "badges": [
        {
          "name": "bestseller",
          "label": "Best Seller"
        },
        {
          "name": "top rated",
          "label": "Top Rated"
        }
      ],
      "categories": [
        "Tools",
        "Power Tools",
        "Drills",
        "Hammer Drills"
      ],
      "fulfillment": {
        "in_stock": true,
        "free_shipping": true,
        "pickup_available": true,
        "delivery_available": true,
        "store_quantity": 9,
        "online_quantity": 20
      },
      "collection": null,
      "returnable": "90-Day",
      "product_department": "Hammer Drills",
      "product_type": "MERCHANDISE"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Home Depot Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/homedepot/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "dewalt drill"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
