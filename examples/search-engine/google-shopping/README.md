# Google Shopping API: Python example

Search Google Shopping for products, prices, merchants, ratings, reviews, and stock availability.

A working Python example for the DataGuru **Google Shopping API**, a Google Shopping scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-shopping/
- Documentation: https://dataguru.cc/documentation/google-shopping/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/shopping`
- Price: $0.005 per successful request ($5.00 per 1,000). New accounts get $1.00 of free credit.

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
        "product_title": "string",
        "product_id": "1234567890",
        "thumbnail_images": [
          "string"
        ],
        "direct_merchant_links": [
          "string"
        ],
        "base_price": "string",
        "shipping_cost": 0.0,
        "total_calculated_price": "string",
        "currency": "USD",
        "seller_store_name": "string",
        "merchant_rating": 0.0,
        "product_rating": 0.0,
        "stock_status": "In stock",
        "discount_badges": [
          "string"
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
- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
