# Etsy Product Details API: Python example

Get listing details from an Etsy product URL, including price and discount, stock, variations, ratings and reviews, shipping, materials, images, description and shop information.

A working Python example for the DataGuru **Etsy Product Details API**, a Etsy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/etsy-product-details/
- Documentation: https://dataguru.cc/documentation/etsy-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/etsy/products/details`
- Price: $0.0031 per successful request ($3.10 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Two-letter country code (default US). Prices and shipping are shown for that country. |
| `product_url` | string | yes | Full Etsy listing URL (e.g. https://www.etsy.com/listing/1016735270/leather-duffel-weekender-bag-men). |

## Response

Top-level fields: `listing_id`, `title`, `url`, `location`, `description`, `price`, `availability`, `quantity_available`, `rating`, `review_count`, `category`, `breadcrumbs`, `materials`, `images`, `variations`, `shipping`, `shop`, `listed_on`, `reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "listing_id": "4480876782",
  "title": "Personalized Gift for Him Leather Duffle Bag & Toiletry Bag and Luggage Tag Set",
  "url": "https://www.etsy.com/listing/4480876782/personalized-gift-for-him-leather-duffle",
  "description": "Personalized Gift for Him Leather Duffle Bag & Toiletry Bag and Luggage Tag Combo Set\n\nBest Gift Set for Graduation, Groomsmen, Fathers day, Mothers Day, Birthday, Anniversary, Valentines Day, Wedding, Christmas\n\nDuffle Bag Size: 21 x 11 x 11 inches\n\nToiletry Bag Size: 9.5 x 4.5 x 4.5 inches\n\nLuggage Tag\n\nPersonalization:We can engrave initials, names and logo\nYou can chose one of the our…",
  "price": {
    "current_price": 140,
    "min_price": 140,
    "max_price": 160,
    "original_price": 350,
    "discount_percent": 60,
    "currency": "USD"
  },
  "availability": "in_stock",
  "quantity_available": 1804,
  "rating": 4.5,
  "review_count": 43,
  "category": "Bags & Purses < Luggage & Travel < Duffel Bags",
  "breadcrumbs": [
    "Bags & Purses",
    "Luggage & Travel",
    "Duffel Bags"
  ],
  "materials": [
    "Leather",
    "Cowhide",
    "Brass"
  ],
  "images": [
    "https://i.etsystatic.com/32655831/r/il/edc0ca/7911819871/il_fullxfull.7911819871_p66v.jpg",
    "https://i.etsystatic.com/32655831/r/il/a9132e/7863857748/il_fullxfull.7863857748_6966.jpg",
    "https://i.etsystatic.com/32655831/r/il/a01779/7863856628/il_fullxfull.7863856628_e9yc.jpg",
    "https://i.etsystatic.com/32655831/r/il/7e9a81/8826001668/il_fullxfull.8826001668_k54l.jpg",
    "https://i.etsystatic.com/32655831/r/il/c719a2/7863856632/il_fullxfull.7863856632_cil6.jpg"
  ],
  "variations": [
    {
      "name": "Primary color",
      "options": [
        {
          "value": "Black",
          "sold_out": true
        },
        {
          "value": "Dark Brown",
          "sold_out": true
        }
      ]
    },
    {
      "name": "Personalization",
      "options": [
        {
          "value": "No Personalization ($140.00)",
          "sold_out": false
        },
        {
          "value": "Add Personalization ($160.00)",
          "sold_out": false
        }
      ]
    }
  ],
  "shipping": {
    "cost": 0,
    "currency": "USD",
    "ships_from": "US",
    "ships_to": "US",
    "handling_days_min": null,
    "handling_days_max": null,
    "transit_days_min": null,
    "transit_days_max": null
  },
  "shop": {
    "name": "IlgarLeather",
    "shop_id": "32655831",
    "url": "https://www.etsy.com/shop/IlgarLeather",
    "logo": "https://i.etsystatic.com/32655831/r/isla/0bb0ba/57259428/isla_500x500.57259428_35sqlh32.jpg",
    "rating": 4.7,
    "review_count": 5700,
    "sales": 20300,
    "star_seller": false
  },
  "listed_on": "Dec 14, 2026",
  "reviews": [
    {
      "rating": 5,
      "date": "2026-12-15",
      "author": "Jeremy Fare",
      "text": "Very nice quality, arrived quickly"
    },
    {
      "rating": 5,
      "date": "2026-12-12",
      "author": "Raineisha Warren",
      "text": "Arrived super fast and great quality"
    },
    {
      "rating": 5,
      "date": "2026-12-12",
      "author": "Deborah S Boone",
      "text": "I highly recommend this store and this product. The owners are courteous, the quality of the item is high, and the delivery time was unexpectedly short. I bought this item, personalized, for my grandson for Christmas. I know that he is going to love it."
    }
  ],
  "location": "US",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Etsy Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/etsy/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.etsy.com/listing/1301860928/personalized-leather-duffle-bag-handmade"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
