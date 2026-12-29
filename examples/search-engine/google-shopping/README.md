# Google Shopping API: Python example

Search Google Shopping for products, prices, merchants, ratings, reviews, and stock availability.

A working Python example for the DataGuru **Google Shopping API**, a Google Shopping scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-shopping/
- Documentation: https://dataguru.cc/documentation/google-shopping/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/shopping`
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
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Maximum number of products to return (1-100). Default: `20`. |
| `query` | string | yes | Search keyword for products or full Google Shopping search URL, e.g. "Sony WH-1000XM5". |
| `url` | string | no | Full Google Shopping search URL. |

## Response

Top-level fields: `product_title`, `product_id`, `thumbnail_images`, `direct_merchant_links`, `base_price`, `shipping_cost`, `total_calculated_price`, `currency`, `seller_store_name`, `merchant_rating`, `product_rating`, `stock_status`, `discount_badges`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "data": [
    {
      "product_feed": {
        "product_title": "Sony WH-1000XM5SA Wireless Noise-Cancelling Headphones",
        "product_id": null,
        "thumbnail_images": [
          "https://encrypted-tbn1.gstatic.com/shopping?q=tbn:ANd9GcQkO9AZPWL1MOE0Q6owCXai09uBoOAA4UXexE71JWPrndCqqvvfrOcaJxcSV16W4WiF_8nbINKfRKcuAxTxqTVyQbEc2HcwGu_2KEf0yrGqydC1idAwub5M9A"
        ],
        "direct_merchant_links": [],
        "base_price": "$241.08",
        "shipping_cost": 0.0,
        "total_calculated_price": "$241.08",
        "currency": "USD",
        "seller_store_name": "eBay - super000170",
        "merchant_rating": null,
        "product_rating": 4.4,
        "stock_status": null,
        "discount_badges": [
          "5% OFF"
        ]
      }
    },
    {
      "product_feed": {
        "product_title": "Sony headphones wh1000xm5",
        "product_id": null,
        "thumbnail_images": [
          "https://encrypted-tbn3.gstatic.com/shopping?q=tbn:ANd9GcQtYZmsYO4Wpaw_pSjecDxGFuRg6i3RgLFZN5lGMqdISMVX7cUugb4f8Lv7nNiSw_J743cMicyW3HWToVgfRktiXi49BpKIw2EXE6e_0OBCagViqSRt4aGi"
        ],
        "direct_merchant_links": [],
        "base_price": "$200.00",
        "shipping_cost": 0.0,
        "total_calculated_price": "$200.00",
        "currency": "USD",
        "seller_store_name": "Poshmark",
        "merchant_rating": null,
        "product_rating": 4.6,
        "stock_status": null,
        "discount_badges": [
          "36% OFF"
        ]
      }
    },
    {
      "product_feed": {
        "product_title": "Sony WH-1000XM5 Wireless Noise-Canceling Over-the-Ear Headphones - Silver - Electronics | Size: s",
        "product_id": null,
        "thumbnail_images": [
          "https://encrypted-tbn2.gstatic.com/shopping?q=tbn:ANd9GcSMsAJ_W2hsmoWNT2SnUijxzTqYURfv3bE_FP7r6pIUTavxLdPIYFVFCPz-ifHbd9U4KDbS9ZijtmiDlpluPRnKT4eMyeZ6"
        ],
        "direct_merchant_links": [],
        "base_price": "$119.00",
        "shipping_cost": 0.0,
        "total_calculated_price": "$119.00",
        "currency": "USD",
        "seller_store_name": "Mercari",
        "merchant_rating": null,
        "product_rating": 4.6,
        "stock_status": null,
        "discount_badges": [
          "7% OFF"
        ]
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Shopping",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/shopping" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Sony WH-1000XM5"}'
```

## Related APIs

- [Google Search](../../search-engine/google-search/) (https://dataguru.cc/apis/google-search/)
- [Google Images](../../search-engine/google-images/) (https://dataguru.cc/apis/google-images/)
- [Google News](../../search-engine/google-news/) (https://dataguru.cc/apis/google-news/)
- [Brave Web Search](../../search-engine/brave-web-search/) (https://dataguru.cc/apis/brave-web-search/)
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
