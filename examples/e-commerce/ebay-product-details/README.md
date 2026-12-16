# eBay Product Details API: Python example

Scrape eBay product details, price, condition, seller feedback, specifications, shipping, and return policies.

A working Python example for the DataGuru **eBay Product Details API**, a eBay scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/ebay-product-details/
- Documentation: https://dataguru.cc/documentation/ebay-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/products/details`
- Price: $0.0013 per successful request ($1.30 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [eBay Search](../../e-commerce/ebay-search/) to find a `product_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US). Default: `US`. |
| `product_url` | string | yes | Full eBay Product URL or Item ID (e.g. 168130314813 or https://www.ebay.com/itm/168130314813). |

## Response

Top-level fields: `title`, `itemId`, `product_category`, `seller`, `likes`, `price`, `extracted_price`, `listing_lifecycle`, `condition`, `condition_snippet`, `is_buy_it_now`, `buy_it_now_link`, `availability`, `main_image`, `images`, `shipping_details`, `return_details`, `payment_methods`, `extensions`, `specifications`, `upc`, `item_description_from_seller`, `product`, `about_seller`, `sections`, `sold_out`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_results": {
    "title": "2020 Apple MacBook Pro 13&#034; i7 2.3GHz/16GB/51<wbr/>2GB - (Space Gray) A2251 w/Warranty",
    "itemId": "374922753524",
    "product_category": [],
    "seller": {
      "name": "Tek Deals Store",
      "reviews": "93705",
      "positive_feedback_percent": "99.9%",
      "thumbnail": "https://i.ebayimg.com/images/g/3nkAAeSwrYtqtWz4/s-l64.jpg"
    },
    "likes": 1,
    "price": "US 401.00",
    "extracted_price": 401.0,
    "listing_lifecycle": "2027-01-08T18:25:43.000Z",
    "condition": "",
    "condition_snippet": "",
    "is_buy_it_now": true,
    "buy_it_now_link": "https://www.ebay.com/atc/binctr?item=374922753524&quantity=1&fromPage=4429486&rev=95&fb=1&gch=1",
    "availability": "350 sold",
    "main_image": "https://i.ebayimg.com/thumbs/images/g/6ogAAOSwwy9k-1kS/s-l300.webp",
    "images": [
      {
        "link": "https://i.ebayimg.com/thumbs/images/g/6ogAAOSwwy9k-1kS/s-l300.webp",
        "variant": "2020 MacBook Pro 13″ in space gray with black trim, displaying home screen apps and weather."
      },
      {
        "link": "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7",
        "variant": "2020 Apple MacBook Pro 13\" i7 2.3GHz/16GB/512GB in space gray with 1-year warranty, battery life, and “What’s In The Box” text."
      }
    ],
    "shipping_details": {
      "shipping_cost": "Free",
      "delivery_estimate": "",
      "zip_code": "",
      "full_delivery_text": "Located in: San Marcos, California, United States",
      "seller_location": "Located in: San Marcos, California, United States"
    },
    "return_details": {
      "full_return_text": "30 days returns . Seller pays for return shipping .",
      "return_period": "30 days returns",
      "return_shipping_paid_by": "Seller",
      "accepts_returns": true
    },
    "payment_methods": [
      "Klarna Installment",
      "PayPal",
      "Venmo",
      "Google Pay",
      "Visa"
    ],
    "extensions": [
      "Add to watchlist - 1.6K watchers"
    ],
    "specifications": [
      {
        "name": "Condition",
        "value": "Good - RefurbishedThe item shows moderate wear and is backed by a one year warranty. It is fully functional and has been professionally refurbished, inspected and cleaned to good condition by qualified sellers. The item includes original or new accessories and will come in a new generic packaging. See the seller's listing for full details.See all condition definitionsopens in a new window or tab"
      },
      {
        "name": "Seller Notes",
        "value": "“Signs of wear do not affect the normal use/functions of the item. Does not come in its original ...Read moreabout the seller notes“Signs of wear do not affect the normal use/functions of the item. Does not come in its original packaging.”Read Lessabout the seller notes"
      }
    ],
    "upc": "",
    "item_description_from_seller": "https://itm.ebaydesc.com/itmdesc/374922753524?t=1793839226000&category=111422&seller=tekdeals&excSoj=1&ver=909319351&excTrk=1&lsite=0&ittenable=true&domain=ebay.com&descgauge=1&cspheader=1&oneClk=2&secureDesc=1&epbedesc=1&lang=en",
    "product": {
      "product_id": "374922753524",
      "rating": 5,
      "feature_rating": [
        {
          "text": "Accurate description",
          "percentage": 97
        },
        {
          "text": "Reasonable shipping cost",
          "percentage": 101
        }
      ],
      "reviews": 93705,
      "reviews_histogram": {
        "1": 7,
        "2": 20,
        "3": 66,
        "4": 14042,
        "5": 79570
      }
    },
    "about_seller": {
      "name": "Tek Deals Store",
      "bio": "",
      "positive_feedback_percent": 99.9,
      "items_sold": 350,
      "joined": "",
      "link": "https://www.ebay.com/str/tekdealsstore?_trksid=p4429486.m3561.l161210",
      "contact": "",
      "feature_rating": [
        {
          "text": "Accurate description",
          "rating": 4.84
        },
        {
          "text": "Reasonable shipping cost",
          "rating": 5.05
        }
      ],
      "popular_categories": [],
      "reviews": {
        "all_products": {
          "total": 93705,
          "reviews": []
        }
      }
    },
    "sections": [],
    "sold_out": false
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "eBay Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ebay/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
