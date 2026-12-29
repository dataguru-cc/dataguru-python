# TikTok Shop API: Python example

Scrape TikTok Shop product details, sale price, sales count, creator commission rate and seller profile.

A working Python example for the DataGuru **TikTok Shop API**, a TikTok Shop scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tiktok-shop/
- Documentation: https://dataguru.cc/documentation/tiktok-shop/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/shop`
- Price: $0.0035 per successful request ($3.50 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | TikTok Shop product URL or ID (e.g. https://shop.tiktok.com/view/product/1732456455872549375) |

## Response

Top-level fields: `tiktok_shop`, `error`, `product_id`, `product_url`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "tiktok_shop": {
    "product_id": "1732456455872549375",
    "product_url": "https://shop.tiktok.com/view/product/1732456455872549375",
    "product_title": "Womens Nike V5 RNR",
    "brand": "NIKE",
    "flash_sale_price": 105.95,
    "original_price": null,
    "currency": "USD",
    "currency_symbol": "$",
    "price_display": "$105.95",
    "total_sold_units": 1099,
    "sold_count_note": {
      "title": "Items sold",
      "text": "The number of items sold globally since this item was listed on TikTok Shop excluding items that have been returned."
    },
    "commission_rate_for_creators_pct": null,
    "default_sku_id": "1732456456230769151",
    "status": 1,
    "images": [
      "https://p16-oec-general-useast5.ttcdn-us.com/tos-useast5-i-omjb5zjo8w-tx/7d79f0438e5a4a70968da2fe53f841fb~tplv-fhlh96nyum-crop-webp:800:800.webp?dr=12190&t=555f072d&ps=933b5bde&shp=c940a200&shcp=9b759fb9&idc=useast5&from=3376456192",
      "https://p16-oec-general-useast5.ttcdn-us.com/tos-useast5-i-omjb5zjo8w-tx/7d6107ab563a464e9290afacadf7493f~tplv-fhlh96nyum-crop-webp:800:800.webp?dr=12190&t=555f072d&ps=933b5bde&shp=c940a200&shcp=9b759fb9&idc=useast5&from=3376456192",
      "https://p16-oec-general-useast5.ttcdn-us.com/tos-useast5-i-omjb5zjo8w-tx/9c2d6260e4184825b6ca94917e63bc73~tplv-fhlh96nyum-crop-webp:800:800.webp?dr=12190&t=555f072d&ps=933b5bde&shp=c940a200&shcp=9b759fb9&idc=useast5&from=3376456192",
      "https://p16-oec-general-useast5.ttcdn-us.com/tos-useast5-i-omjb5zjo8w-tx/c1de1f7778774a8db0977b4138c7c43c~tplv-fhlh96nyum-crop-webp:800:800.webp?dr=12190&t=555f072d&ps=933b5bde&shp=c940a200&shcp=9b759fb9&idc=useast5&from=3376456192",
      "https://p16-oec-general-useast5.ttcdn-us.com/tos-useast5-i-omjb5zjo8w-tx/1ca320f1924646fc95d3bd66f62ffe68~tplv-fhlh96nyum-crop-webp:800:800.webp?dr=12190&t=555f072d&ps=933b5bde&shp=c940a200&shcp=9b759fb9&idc=useast5&from=3376456192"
    ],
    "main_image": "https://p16-oec-general-useast5.ttcdn-us.com/tos-useast5-i-omjb5zjo8w-tx/7d79f0438e5a4a70968da2fe53f841fb~tplv-fhlh96nyum-crop-webp:800:800.webp?dr=12190&t=555f072d&ps=933b5bde&shp=c940a200&shcp=9b759fb9&idc=useast5&from=3376456192",
    "categories": null,
    "breadcrumb": null,
    "specifications": [
      {
        "name": "Brand",
        "value": "NIKE"
      },
      {
        "name": "Insole cushioning",
        "value": "Foam"
      }
    ],
    "sale_props": [
      {
        "prop_id": "7653414728655718158",
        "prop_name": "Size",
        "has_image": false,
        "values": [
          {
            "prop_value_id": "7652734647867180813",
            "prop_value": "6",
            "image": null
          },
          {
            "prop_value_id": "7641909356543428374",
            "prop_value": "6.5",
            "image": null
          }
        ]
      },
      {
        "prop_id": "7653167235739387661",
        "prop_name": "Color",
        "has_image": false,
        "values": [
          {
            "prop_value_id": "7654616450722170638",
            "prop_value": "White",
            "image": null
          }
        ]
      }
    ],
    "skus": [
      {
        "sku_id": "1732456456230769151",
        "status": 1,
        "stock": 54,
        "purchase_limit": 200,
        "warehouse_id": "7601117482002335519",
        "price": 105.95,
        "currency": "USD",
        "sale_props": [
          {
            "prop_id": "7653414728655718158",
            "prop_name": "Size",
            "prop_value_id": "7652734647867180813",
            "prop_value": "6"
          },
          {
            "prop_id": "7653167235739387661",
            "prop_name": "Color",
            "prop_value_id": "7654616450722170638",
            "prop_value": "White"
          }
        ]
      },
      {
        "sku_id": "1732456456230834687",
        "status": 2,
        "stock": 0,
        "purchase_limit": 200,
        "warehouse_id": "7601117482002335519",
        "price": 105.95,
        "currency": "USD",
        "sale_props": [
          {
            "prop_id": "7653414728655718158",
            "prop_name": "Size",
            "prop_value_id": "7641909356543428374",
            "prop_value": "6.5"
          },
          {
            "prop_id": "7653167235739387661",
            "prop_name": "Color",
            "prop_value_id": "7654616450722170638",
            "prop_value": "White"
          }
        ]
      }
    ],
    "description": {
      "bullets": [
        "Mesh upper",
        "Synthetic overlays",
        "Traditional lacing system",
        "Padded ankle collar",
        "Foam midsole"
      ],
      "text": "Buy Womens Nike V5 RNR on TikTok Shop. Discover great prices on  and get free shipping on eligible items. Shop now for exclusive deals!"
    },
    "shipping": {
      "free_shipping": false,
      "reachable": true,
      "delivery_name": "Standard shipping",
      "delivery_min_days": 1,
      "delivery_max_days": 4,
      "lead_time": "Dec 16 - Dec 19",
      "shipping_fee": 10.95,
      "shipping_fee_currency": "USD",
      "original_shipping_fee": 10.95,
      "logistics_service_id": "7129736060325594926",
      "descriptions": [
        "Estimated delivery Dec 16 – 19",
        "Usually ships next day",
        "$10.95 shipping on this order"
      ]
    },
    "promotions": null,
    "reviews": {
      "product_rating": 4.4,
      "review_count": 82,
      "has_more": null,
      "rating_breakdown": null,
      "samples": null
    },
    "shop_seller_profile": {
      "seller_name": "DTLR",
      "seller_id": "7494385972082738687",
      "global_seller_id": "7494385972082738687",
      "creator_name": "DTLR",
      "shop_link": "https://shop.tiktok.com/us/store/dtlr/7494385972082738687",
      "shop_logo": "https://p16-oec-general-useast5.ttcdn-us.com/tos-useast5-i-omjb5zjo8w-tx/f196073ea0f646fe8de8238e1f59d00f~tplv-fhlh96nyum-resize-webp:300:300.webp?dr=12185&t=555f072d&ps=933b5bde&shp=905da467&shcp=e1be8f53&idc=useast5&from=2422056039",
      "shop_rating": 4.7,
      "best_rating": 5.0,
      "worst_rating": 0.0,
      "followers_count": 113677,
      "format_followers_count": "113.6K+",
      "sold_count": 129733,
      "format_sold_count": "129.7K",
      "review_count": 15482,
      "product_count": 4601,
      "video_count": 6721,
      "region": "US",
      "identity_label": "OFFICIAL SHOP",
      "description": "Shop DTLR on TikTok Shop! 129.7K sold, 113.6K+ followers. 92+% positive feedback. 0+% Ships in 48h, 67+% replies in 24h. Join the trend!"
    }
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TikTok Shop",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tiktok/shop" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://shop.tiktok.com/view/product/<product-id>"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
