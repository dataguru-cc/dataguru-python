# Walmart Search API: Python example

Search Walmart by keyword or search URL and get matching products, seller details, ratings and reviews.

A working Python example for the DataGuru **Walmart Search API**, a Walmart scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/walmart-search/
- Documentation: https://dataguru.cc/documentation/walmart-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/walmart/search`
- Price: $0.0036 per successful request ($3.60 per 1,000). New accounts get $1.00 of free credit.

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
| `page` | integer | no | Page number of search results. Default: `1`. |
| `query` | string | yes | Search keyword or full Walmart search URL (e.g. "air fryer" or "https://www.walmart.com/search?q=air+fryer"). |

## Response

Top-level fields: `title`, `description`, `totalItemCount`, `item`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_results": [
    {
      "title": "Results for \"air fryer\"",
      "description": null,
      "totalItemCount": 2045,
      "item": [
        {
          "title": "Mainstays Air Fryer, 2.2 Quart, 1150W, Arctic Black with Non-Stick Basket",
          "id": "71THXJTTSOJK",
          "usItemId": "14869163406",
          "type": "VARIANT",
          "thumbnail": "https://i5.walmartimages.com/seo/Mainstays-Air-Fryer-2-2-Quart-1150W-Arctic-Black-with-Non-Stick-Basket_febdb09c-4fdd-42fe-bb1a-9a30ee71b20f.a73b397aebcabc4231ab8d1425f36ff9.jpeg?odnHeight=180&odnWidth=180&odnBg=FFFFFF",
          "brand": null,
          "canonicalUrl": "https://www.walmart.com/ip/Mainstays-Air-Fryer-2-2-Quart-1150W-Arctic-Black-with-Non-Stick-Basket/14869163406?classType=VARIANT",
          "returnPolicy": {
            "returnable": null,
            "freeReturns": null,
            "returnWindow": {
              "value": null,
              "unitType": "Day"
            },
            "returnPolicyText": null
          },
          "shipping": "",
          "free_shipping": false,
          "two_day_shipping": false,
          "free_shipping_with_walmart_plus": false,
          "primary_offer": {
            "offer_id": "2E21891C1EDC3F2D8B4916E445EC1072"
          },
          "multiple_options_available": true,
          "rating": 4.5,
          "reviews": 8489,
          "seller_id": "F55CDC31AB754BB68FE0B39041159D63",
          "catalogSellerId": "0",
          "seller_name": "Walmart.com",
          "availability_status": "In stock",
          "current_price": "$29.98",
          "before_price": "",
          "price_range_string": "$29.98 - $49.00",
          "sponsored": false
        },
        {
          "title": "7.5 QT Air Fryer, 95% Less Oil, 360°Air Circulation, 8-in-1 Air Fryer Oven with Grill Plate, Digital LED Touch Screen, Visible Window & Light, Large Capacity Air Fryer with 8 Presets, Nonstick Black",
          "id": "643K2B0PIWJP",
          "usItemId": "20651661706",
          "type": "VARIANT",
          "thumbnail": "https://i5.walmartimages.com/seo/7-5-QT-Air-Fryer-95-Less-Oil-360-Air-Circulation-8-in-1-Air-Fryer-Oven-Grill-Plate-Digital-LED-Touch-Screen-Visible-Window-Light-Large-Capacity-Air-F_2711f272-0a76-4e4a-a5cf-606a82b94808.467fe5997edbc25da099f6328e4961de.jpeg?odnHeight=180&odnWidth=180&odnBg=FFFFFF",
          "brand": null,
          "canonicalUrl": "https://www.walmart.com/ip/7-5-QT-Air-Fryer-95-Less-Oil-360-Air-Circulation-8-in-1-Air-Fryer-Oven-Grill-Plate-Digital-LED-Touch-Screen-Visible-Window-Light-Large-Capacity-Air-F/20651661706?classType=VARIANT&athbdg=L1800",
          "returnPolicy": {
            "returnable": null,
            "freeReturns": null,
            "returnWindow": {
              "value": null,
              "unitType": "Day"
            },
            "returnPolicyText": null
          },
          "shipping": "$23.00",
          "free_shipping": false,
          "two_day_shipping": false,
          "free_shipping_with_walmart_plus": false,
          "primary_offer": {
            "offer_id": "C332976185F736CA80EC67BDBE1BC7F8"
          },
          "multiple_options_available": false,
          "rating": 4.4,
          "reviews": 508,
          "seller_id": "7CB376F877894EB6967F37B4F6D02DD8",
          "catalogSellerId": "103082009",
          "seller_name": "JINGHUITONG OFFICIAL",
          "availability_status": "In stock",
          "current_price": "$56.99",
          "before_price": "$459.88",
          "price_range_string": "",
          "sponsored": false
        }
      ]
    },
    {
      "title": "4 stars and above",
      "description": null,
      "totalItemCount": 10,
      "item": [
        {
          "title": "7 Qt Air Fryer , 1700W, 8-in-1 Touch Controls, ,Stainless Steel,Glass Viewing Window, Nonstick & Dishwasher Safe Frying Basket",
          "id": "5UL45LKAHDCX",
          "usItemId": "20976522906",
          "type": "VARIANT",
          "thumbnail": "https://i5.walmartimages.com/seo/5-Qt-Large-Capacity-Air-Fryer-Black-LED-Touch-Screen-Nonstick-Dishwasher-Safe-Basket-Healthy-Home-Cooking_d66cade9-f7fe-46a6-b4d1-91dd146376a3.cdcff8f71fc6ec989d320dcb90551d9a.jpeg?odnHeight=180&odnWidth=180&odnBg=FFFFFF",
          "brand": null,
          "canonicalUrl": "https://www.walmart.com/ip/5-Qt-Large-Capacity-Air-Fryer-Black-LED-Touch-Screen-Nonstick-Dishwasher-Safe-Basket-Healthy-Home-Cooking/20976522906?classType=VARIANT&athbdg=L1800",
          "returnPolicy": {
            "returnable": null,
            "freeReturns": null,
            "returnWindow": {
              "value": null,
              "unitType": "Day"
            },
            "returnPolicyText": null
          },
          "shipping": "",
          "free_shipping": false,
          "two_day_shipping": false,
          "free_shipping_with_walmart_plus": false,
          "primary_offer": {
            "offer_id": "FBFF28E010293225B61D8E7215243E53"
          },
          "multiple_options_available": false,
          "rating": 4.5,
          "reviews": 796,
          "seller_id": "DBFF3F64084A4945BE0070D81E25A0E2",
          "seller_name": "Mguzdi",
          "availability_status": "In stock",
          "current_price": "$69.98",
          "before_price": "$158.00",
          "price_range_string": "",
          "sponsored": true
        },
        {
          "title": "Ninja Air Fryer Pro XL 6.5-Qt, 4-in-1, Air Crisp Technology, Nonstick Crisper Plate, AF180 Black",
          "id": "4S448MZ287YW",
          "usItemId": "5113283415",
          "type": "VARIANT",
          "thumbnail": "https://i5.walmartimages.com/seo/Ninja-Air-Fryer-Pro-XL-6-5-Qt-4-in-1-Air-Crisp-Technology-Nonstick-Crisper-Plate-AF180-Black_fececc23-a965-4628-b7d4-bf9ba169e510.c49c4f561617fcc1d9843380291a6718.jpeg?odnHeight=180&odnWidth=180&odnBg=FFFFFF",
          "brand": null,
          "canonicalUrl": "https://www.walmart.com/ip/Ninja-Air-Fryer-Pro-XL-6-5-Qt-4-in-1-Air-Crisp-Technology-Nonstick-Crisper-Plate-AF180-Black/5113283415?classType=VARIANT&athbdg=L1300",
          "returnPolicy": {
            "returnable": null,
            "freeReturns": null,
            "returnWindow": {
              "value": null,
              "unitType": "Day"
            },
            "returnPolicyText": null
          },
          "shipping": "",
          "free_shipping": false,
          "two_day_shipping": false,
          "free_shipping_with_walmart_plus": false,
          "primary_offer": {
            "offer_id": "0690D5D9B1043071BBDB8582AAB3CEE8"
          },
          "multiple_options_available": false,
          "rating": 4.6,
          "reviews": 8550,
          "seller_id": "F55CDC31AB754BB68FE0B39041159D63",
          "seller_name": "Walmart.com",
          "availability_status": "In stock",
          "current_price": "$98.00",
          "before_price": "$109.00",
          "price_range_string": "",
          "sponsored": true
        }
      ]
    },
    {
      "title": "Results for \"air fryer\"",
      "description": null,
      "totalItemCount": 2045,
      "item": [
        {
          "title": "bella 4 Qt Slim Digital Air Fryer with EverGood™ Ceramic Nonstick Coating, 6 Preset Cooking Options, Oatmilk",
          "id": "2889FBUQ7MQG",
          "usItemId": "5901579739",
          "type": "VARIANT",
          "thumbnail": "https://i5.walmartimages.com/seo/bella-4-Qt-Slim-Digital-Air-Fryer-with-EverGood-Ceramic-Nonstick-Coating-6-Preset-Cooking-Options-Oatmilk_dfa6a515-39d4-4ece-a31a-dcca5d98e65f.5b5a2603e0e0ea720c2cec64e6c0ee7d.jpeg?odnHeight=180&odnWidth=180&odnBg=FFFFFF",
          "brand": null,
          "canonicalUrl": "https://www.walmart.com/ip/bella-4-Qt-Slim-Digital-Air-Fryer-with-EverGood-Ceramic-Nonstick-Coating-6-Preset-Cooking-Options-Oatmilk/5901579739?classType=VARIANT",
          "returnPolicy": {
            "returnable": null,
            "freeReturns": null,
            "returnWindow": {
              "value": null,
              "unitType": "Day"
            },
            "returnPolicyText": null
          },
          "shipping": "",
          "free_shipping": false,
          "two_day_shipping": false,
          "free_shipping_with_walmart_plus": false,
          "primary_offer": {
            "offer_id": "9E845DBE790B3D509AD28F1F9782B4DE"
          },
          "multiple_options_available": true,
          "rating": 4.7,
          "reviews": 3905,
          "seller_id": "F55CDC31AB754BB68FE0B39041159D63",
          "catalogSellerId": "0",
          "seller_name": "Walmart.com",
          "availability_status": "In stock",
          "current_price": "$49.99",
          "before_price": "$59.99",
          "price_range_string": "$49.99 - $116.49",
          "sponsored": false
        },
        {
          "title": "HYSapientia 24QT Dual Zone Air Fryer Oven With Rotisserie,10-in-1 Full Stainless Steel Air Fryer Toaster Oven 1800W For Family Cooking",
          "id": "5OLHK28V8CRQ",
          "usItemId": "19976971506",
          "type": "VARIANT",
          "thumbnail": "https://i5.walmartimages.com/seo/HYSapientia-24QT-Dual-Zone-Air-Fryer-Oven-With-Rotisserie-10-in-1-Full-Stainless-Steel-Air-Fryer-Toaster-Oven-1800W-For-Family-Cooking_31f10997-6672-480c-bf6e-a6ca68dd144f.a0e1329b8ecb03d084f157610ad5402d.jpeg?odnHeight=180&odnWidth=180&odnBg=FFFFFF",
          "brand": null,
          "canonicalUrl": "https://www.walmart.com/ip/HYSapientia-24QT-Dual-Zone-Air-Fryer-Oven-With-Rotisserie-10-in-1-Full-Stainless-Steel-Air-Fryer-Toaster-Oven-1800W-For-Family-Cooking/19976971506?classType=VARIANT&athbdg=L1800",
          "returnPolicy": {
            "returnable": null,
            "freeReturns": null,
            "returnWindow": {
              "value": null,
              "unitType": "Day"
            },
            "returnPolicyText": null
          },
          "shipping": "",
          "free_shipping": false,
          "two_day_shipping": false,
          "free_shipping_with_walmart_plus": false,
          "primary_offer": {
            "offer_id": "15869C5664803CA29ED6EA05ED73C7D3"
          },
          "multiple_options_available": true,
          "rating": 4.0,
          "reviews": 49,
          "seller_id": "F466214D866B4B7096774435F1FAF3CB",
          "catalogSellerId": "101645201",
          "seller_name": "HYSapientia",
          "availability_status": "In stock",
          "current_price": "$149.99",
          "before_price": "$169.99",
          "price_range_string": "$149.99 - $259.99",
          "sponsored": false
        }
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Walmart Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/walmart/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "https://www.walmart.com/search?q=air+fryer"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
