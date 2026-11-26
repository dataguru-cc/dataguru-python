# ASOS Product Search API: Python example

Search ASOS by keyword and get matching fashion products with titles, brands, prices and discounts, colours, images and selling-fast flags.

A working Python example for the DataGuru **ASOS Product Search API**, a ASOS scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/asos-product-search/
- Documentation: https://dataguru.cc/documentation/asos-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/asos/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of search results to return (up to 200). Default: `48`. |
| `location` | string | no | Two-letter country code of the ASOS store to search (default US). Supported: US, GB, AU, FR, DE, AT, IT, ES, NL, SE, DK, PL, PR. Prices are in that store's currency. |
| `query` | string | yes | Search keywords, e.g. "wide leg jeans" |

## Response

Top-level fields: `query`, `location`, `store`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "location": "string",
  "store": "string",
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "product_id": "1234567890",
      "title": "string",
      "brand": "string",
      "url": "https://example.com/...",
      "price": {
        "current_price": 0.0,
        "formatted_current_price": "string",
        "original_price": 0.0,
        "discount_percent": 0,
        "lowest_price_30_days": 0.0,
        "currency": "USD",
        "on_sale": false,
        "is_outlet_price": false
      },
      "colour": "string",
      "colour_way_id": "1234567890",
      "has_more_colours": false,
      "product_code": "string",
      "image": "string",
      "additional_images": [
        "string"
      ],
      "video": "string",
      "is_selling_fast": false,
      "is_restocking_soon": false,
      "is_new": false,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "ASOS Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/asos/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wide leg jeans"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
