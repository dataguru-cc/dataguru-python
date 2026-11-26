# Mercado Libre Product Details API: Python example

Get product details from a Mercado Libre product URL, including price and discount, installments, ratings, seller reputation, stock, specifications, variations, images and description.

A working Python example for the DataGuru **Mercado Libre Product Details API**, a Mercado Libre scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/mercadolibre-product-details/
- Documentation: https://dataguru.cc/documentation/mercadolibre-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/mercadolibre/products/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `product_url` | string | yes | Full Mercado Libre product URL from any supported country site (e.g. https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835). |

## Response

Top-level fields: `item_id`, `catalog_product_id`, `title`, `condition_and_sales`, `url`, `country`, `site`, `price`, `rating`, `review_count`, `brand`, `sku`, `gtin`, `in_stock`, `available_quantity`, `free_shipping`, `fulfillment`, `seller`, `images`, `description`, `specifications`, `variations`, `breadcrumbs`, `category_id`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "item_id": "1234567890",
  "catalog_product_id": "1234567890",
  "title": "string",
  "condition_and_sales": "string",
  "url": "https://example.com/...",
  "country": "string",
  "site": "string",
  "price": {
    "current_price": 0.0,
    "original_price": 0.0,
    "discount_percent": 0.0,
    "currency": "USD",
    "installments": "string"
  },
  "rating": 0.0,
  "review_count": 0,
  "brand": "string",
  "sku": "string",
  "gtin": "string",
  "in_stock": false,
  "available_quantity": "string",
  "free_shipping": false,
  "fulfillment": "string",
  "seller": {
    "name": "string",
    "id": "1234567890",
    "official_store": false,
    "reputation_level": "string",
    "power_seller_status": "string"
  },
  "images": [
    "string"
  ],
  "description": "string",
  "specifications": {},
  "variations": [
    {
      "name": "string",
      "selected": "string",
      "options": [
        "string"
      ]
    }
  ],
  "breadcrumbs": [
    "string"
  ],
  "category_id": "1234567890",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Mercado Libre Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/mercadolibre/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
