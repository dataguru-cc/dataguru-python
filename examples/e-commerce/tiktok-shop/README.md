# TikTok Shop API: Python example

Scrape TikTok Shop product details, sale price, sales count, creator commission rate and seller profile.

A working Python example for the DataGuru **TikTok Shop API**, a TikTok Shop scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tiktok-shop/
- Documentation: https://dataguru.cc/documentation/tiktok-shop/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/shop`
- Price: $0.0009 per successful request ($0.90 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | TikTok Shop product URL or ID (e.g. https://shop.tiktok.com/view/product/1728493011) |

## Response

Top-level fields: `product_id`, `product_title`, `flash_sale_price`, `currency`, `total_sold_units`, `commission_rate_for_creators_pct`, `shop_seller_profile`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "tiktok_shop": {
    "product_id": "1234567890",
    "product_title": "string",
    "flash_sale_price": 0.0,
    "currency": "USD",
    "total_sold_units": 0,
    "commission_rate_for_creators_pct": 0.0,
    "shop_seller_profile": {
      "seller_name": "string",
      "seller_id": "1234567890"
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

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
