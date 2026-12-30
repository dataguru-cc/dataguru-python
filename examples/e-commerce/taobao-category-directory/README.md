# Taobao Category Directory API: Python example

Get the public Taobao category directory from the overseas homepage, with category ids, names, and catalogue URLs.

A working Python example for the DataGuru **Taobao Category Directory API**, a Taobao scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/taobao-category-directory/
- Documentation: https://dataguru.cc/documentation/taobao-category-directory/
- Endpoint: `POST https://api.dataguru.cc/api/v1/taobao/categories`
- Price: $0.0005 per successful request ($0.50 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Country homepage to read the directory from. Default: `SG`. |

## Response

Top-level fields: `location`, `source_url`, `returned_results`, `groups`, `categories`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location": "string",
  "source_url": "https://example.com/...",
  "returned_results": 0,
  "groups": [
    {
      "position": 0,
      "categories": [
        {
          "category_id": "1234567890",
          "name": "string",
          "url": "https://example.com/..."
        }
      ]
    }
  ],
  "categories": [
    {
      "category_id": "1234567890",
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Taobao Category Directory",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/taobao/categories" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "SG"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
