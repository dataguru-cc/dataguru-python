# Walmart Product Details API: Python example

Scrape Walmart product details, pricing, stock, local store pickup, aisle location, and seller info.

A working Python example for the DataGuru **Walmart Product Details API**, a Walmart scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/walmart-products-details/
- Documentation: https://dataguru.cc/documentation/walmart-products-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/walmart/products/details`
- Price: $0.0019 per successful request ($1.90 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Two-letter country code to localise results (e.g. US). Default: `US`. |
| `product_url` | string | yes | Provide the full Walmart Product URL to scrape. |
| `zip_code` | string | no | US ZIP code to check local pickup availability and aisle location (e.g. 75001). |

## Response

Top-level fields: `search_information`, `product_results`, `reviews_results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_information": {
    "location": {
      "postal_code": "95829",
      "province_code": "CA",
      "city": "Sacramento"
    }
  },
  "product_results": {
    "us_item_id": "16101019328",
    "product_id": "67RCRO5D6PS6",
    "variants": [
      "actual_color-whiteicing"
    ],
    "upc": "829486290282",
    "title": "Beautiful 6 Qt Air Fryer with TurboCrisp Technology, EverGood Ceramic Nonstick Coating, White Icing by Drew Barrymore",
    "short_description": "Make weeknight dinners easier (and crispier) with the Beautiful 6qt Air Fryer. Designed with Drew’s signature gold accents and a sleek, touch-activated display, it fits up to 5lb of food—perfect for feeding 5 to 7 people. TurboCrisp™ Technology circulates hot air evenly for fast, golden results with little to no oil. Whether you’re air frying, roasting, reheating or dehydrating, this fryer makes…",
    "detailed_description_html": "<ul>  <li>Made with EverGood™ Ceramic Coating, our signature nonstick coating with no intentionally added PFAS, PTFE, lead or cadmium</li>  <li>TurboCrisp™ technology for fast, crispy and evenly cooked food</li>  <li>75% less fat than traditional deep frying; little to no oil needed</li>  <li>Large 6qt capacity holds up to 5lb food</li>  <li>Feeds 5-7 people and is ideal for chicken wings, small…",
    "category": [
      {
        "name": "Services",
        "url": "https://www.walmart.com/services"
      },
      {
        "name": "Immersive Shopping Suite",
        "url": "https://www.walmart.com/cp/immersive-shopping-suite/2795380"
      }
    ],
    "seller_id": "F55CDC31AB754BB68FE0B39041159D63",
    "seller_name": "Walmart.com",
    "seller_display_name": "Walmart.com",
    "delivery_date": "2026-12-15T22:59:00.000Z",
    "specifications": [
      {
        "name": "Cooking appliance functions",
        "value": "Air Fry, Roast, Reheat, Dehydrate"
      },
      {
        "name": "Volume capacity",
        "value": "6 qt"
      }
    ],
    "product_page_url": "https://www.walmart.com/ip/Beautiful-6-Qt-Air-Fryer-with-TurboCrisp-Technology-EverGood-Ceramic-Nonstick-Coating-White-Icing-by-Drew-Barrymore/16101019328?classType=VARIANT&athbdg=L1300",
    "price_map": {
      "price": 59.0,
      "currency": "USD",
      "was_price": {
        "price": 69.0,
        "price_string": "$69.00",
        "currency_unit": "USD"
      }
    },
    "shipping_fee": {
      "price": 0,
      "priceString": "$0.00"
    },
    "min_quantity": 1,
    "max_quantity": 0,
    "condition_offers": [
      {
        "offer_id": "AB0DB4782BF73F5D92D56A02CCA86420",
        "condition": "New",
        "condition_group": "New",
        "availability": "In stock",
        "in_stock": true,
        "price": 59,
        "price_string": "$59.00"
      }
    ],
    "condition": "New",
    "images": [
      "https://i5.walmartimages.com/seo/Beautiful-6-Qt-Air-Fryer-with-TurboCrisp-Technology-EverGood-Ceramic-Nonstick-Coating-White-Icing-by-Drew-Barrymore_6dbe3973-0fe5-4497-af08-440582489049.bdefddc6b03421093f30c77e4fb81dc7.jpeg",
      "https://i5.walmartimages.com/asr/d6308a3b-c31c-47c0-bc5a-8fc36bac4e29.30655643c3f41f972d0c8013c79008b3.jpeg",
      "https://i5.walmartimages.com/asr/addb5034-40b9-43e8-aada-d730acd90434.eb432bc2671dbc6d2885f13d7771a875.jpeg",
      "https://i5.walmartimages.com/asr/cdd002f7-9af5-4ab4-b0e9-b8637877a883.e78fa27d32de886d6652059b0b8159d2.jpeg",
      "https://i5.walmartimages.com/asr/e4e2e14a-f28c-4d8c-8fce-de462c930f3f.2ddb3fc8cef699f1d042ab49830bd71b.jpeg"
    ],
    "manufacturer": "Beautiful",
    "manufacture_number": "29028",
    "product_type": "Air Fryers",
    "product_type_id": "ib_air_fryers",
    "warranty": {
      "information": "Limited Two-Year Warranty. Sensio Inc. dba Made by Gather™ hereby warrants that for a period of TWO YEARS from the date of purchase, this product will be free from mechanical defects in material and workmanship, and for 90 days in respect to non-mechanical parts. At its sole discretion, Sensio Inc. dba Made by Gather™ will either repair or replace the product found to be defective or issue a…",
      "length": null,
      "url": "https://beautifulbydrew.com/pages/warranty"
    },
    "warnings": [
      {
        "name": "WARNING - California Proposition 65",
        "value": "WARNING: Cancer and Resproductive Harm - www.P65Warnings.ca.gov."
      },
      {
        "name": "State Chemical Disclosure",
        "value": "No"
      }
    ],
    "reviews": 22379,
    "rating": 4.6,
    "offer_id": "AB0DB4782BF73F5D92D56A02CCA86420",
    "offer_type": "ONLINE_AND_STORE",
    "walmart_plus_member": false,
    "early_access_event": false,
    "offers": [
      {
        "seller_id": "F55CDC31AB754BB68FE0B39041159D63",
        "catalog_seller_id": 0,
        "seller_name": "Walmart.com",
        "seller_display_name": "Walmart.com",
        "price": 59.0
      }
    ],
    "variant_swatches": [
      {
        "name": "Actual Color",
        "available_selections": [
          {
            "id": "actual_color-black",
            "name": "Black",
            "products": [
              {
                "product_id": "4GV6N6WHZ2JC",
                "dataguru_link": "https://api.dataguru.com/walmart/product?api_key=&product_id=4GV6N6WHZ2JC",
                "variants": [
                  "actual_color-black"
                ],
                "in_stock": "OUT_OF_STOCK",
                "price_map": {
                  "price": 59.0,
                  "currency": "USD",
                  "was_price": {
                    "price": 69.0,
                    "price_string": "$69.00",
                    "currency_unit": "USD"
                  }
                }
              }
            ]
          },
          {
            "id": "actual_color-blacksesame",
            "name": "Black Sesame",
            "products": [
              {
                "product_id": "7BVKG2L72WKI",
                "dataguru_link": "https://api.dataguru.com/walmart/product?api_key=&product_id=7BVKG2L72WKI",
                "variants": [
                  "actual_color-blacksesame"
                ],
                "in_stock": "OUT_OF_STOCK",
                "price_map": {
                  "price": 59.0,
                  "currency": "USD",
                  "was_price": {
                    "price": 69.0,
                    "price_string": "$69.00",
                    "currency_unit": "USD"
                  }
                }
              }
            ]
          }
        ]
      }
    ],
    "description": "Made with EverGood™ Ceramic Coating, our signature nonstick coating with no intentionally added PFAS, PTFE, lead or cadmium TurboCrisp™ technology for fast, crispy and evenly cooked food 75% less fat than traditional deep frying; little to no oil needed Large 6qt capacity holds up to 5lb food Feeds 5-7 people and is ideal for chicken wings, small roast chickens, pastries, burgers and more 4…",
    "has_seller_badge": null,
    "brand": "Beautiful",
    "standard_delivery_date": "2026-12-15T22:59:00.000Z",
    "fulfillment_type": "FC",
    "in_stock": true,
    "out_of_stock": false,
    "price": 59.0,
    "currency": "USD",
    "was_price": 69.0,
    "fulfillment_badge": null,
    "fulfillment_title": "title_shipToHome_date_delivery"
  },
  "reviews_results": {
    "ratings": [
      {
        "starts": 1,
        "count": 1175,
        "stars": 1,
        "percentage": 5.0
      },
      {
        "starts": 2,
        "count": 376,
        "stars": 2,
        "percentage": 2.0
      }
    ],
    "reviews": {
      "rating": 4.6,
      "count": 22379,
      "recommended_percentage": 45,
      "top_positive": {
        "title": "Excellent!",
        "text": "I've used this air fryer only a few times so far, but I'm already very impressed by it. It's extremely easy to operate, the basket is plenty roomy, and it's easy to clean. The basket is nonstick and my food comes out crispy in a much shorter time than it would take in the oven.\n\nAll of that and it looks good, too. I'm very pleased!",
        "rating": 5.0,
        "positive_feedback": 4,
        "negative_feedback": 0,
        "review_submission_time": "2/23/2026",
        "user_nickname": "Peggy",
        "customer_type": [
          "VerifiedPurchaser"
        ]
      },
      "top_negative": {
        "title": "this is not the same one",
        "text": "I ordered the beautiful six quart air fryer 3 years ago and it was great. I ordered another one and it came previously used obviously and not the same quality as the previous one I had. the plastic looks cheap the door doesn't close flushed. in the description the measurements do not match the item I got.",
        "rating": 1.0,
        "positive_feedback": 5,
        "negative_feedback": 0,
        "review_submission_time": "3/4/2026",
        "user_nickname": "christine",
        "customer_type": [
          "VerifiedPurchaser"
        ]
      },
      "top_mentions": [
        {
          "score_percentage": null,
          "name": "Design",
          "count": 1627
        },
        {
          "score_percentage": null,
          "name": "Ease Of Use",
          "count": 673
        }
      ],
      "customer_reviews": [
        {
          "title": "Beautiful in Every Way! 🩷 ⭐⭐⭐⭐⭐",
          "text": "This is my second Beautiful by Drew Barrymore air fryer, so I already know how well these appliances perform.  My original has served me well, and I was excited to upgrade to this 6-quart model.\n\nFirst, the color is absolutely gorgeous! The soft blush pink is even prettier in person, it's more of a light peach color and the tomato-red trim and gold handle are beautiful finishing touches. It looks…",
          "rating": 5.0,
          "review_submission_time": "11/17/2026",
          "user_nickname": "PBJ",
          "customer_type": [
            "VerifiedPurchaser",
            "top1000Contributor"
          ]
        },
        {
          "title": "Pleasantly surprised Recommend Purchase",
          "text": "Very happy so far! Love the large 6qt drawer but smaller appliance in general than previous one owed and have ordered several and returned bc they were so big on counter. I have used it 5-10 times it air fry's very consistently each use and over entire basket, no one side more done. The reheat options has preselected temp so I haven't overcooked in attempt to thoroughly reheat an item. Easy to…",
          "rating": 5.0,
          "review_submission_time": "12/8/2026",
          "user_nickname": "janice",
          "customer_type": [
            "VerifiedPurchaser"
          ]
        }
      ]
    }
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Walmart Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/walmart/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.walmart.com/ip/New-Gourmia-1700W-6-Slice-Digital-Toaster-Oven-Air-Fryer-With-19-One-Touch-Presets-Stainless-Steel/1438286796?classType=VARIANT&athbdg=L1102"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
