# DirectMacro Product Details API: Python example

Scrape DirectMacro product details from a product URL or manufacturer part number, including price, condition, stock, specifications, images, and identifiers.

A working Python example for the DataGuru **DirectMacro Product Details API**, a Direct Macro scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/directmacro-product-details/
- Documentation: https://dataguru.cc/documentation/directmacro-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/directmacro/products/details`
- Price: $0.0011 per successful request ($1.10 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [DirectMacro Search](../../e-commerce/directmacro-search/) to find a `product_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `product_url` | string | yes | Full DirectMacro product URL or manufacturer part number. |

## Response

Top-level fields: `product_id`, `sku`, `mpn`, `gtin`, `title`, `url`, `brand`, `manufacturer`, `condition`, `availability`, `price`, `currency`, `description`, `main_image`, `images`, `breadcrumbs`, `specifications`, `shipping`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "1234567890",
  "sku": "string",
  "mpn": "string",
  "gtin": "string",
  "title": "string",
  "url": "https://example.com/...",
  "brand": "string",
  "manufacturer": "string",
  "condition": "string",
  "availability": "string",
  "price": 0.0,
  "currency": "USD",
  "description": "string",
  "main_image": "string",
  "images": [
    "string"
  ],
  "breadcrumbs": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "specifications": [
    {
      "group": "string",
      "name": "string",
      "value": "string"
    }
  ],
  "shipping": {
    "price": 0.0,
    "currency": "USD"
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "DirectMacro Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/directmacro/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
