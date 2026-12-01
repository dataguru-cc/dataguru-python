# Amazon Appstore API: Python example

Scrape an Amazon Appstore (MAS) app listing for title, price, developer info, permissions, screenshots and technical details.

A working Python example for the DataGuru **Amazon Appstore API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-appstore/
- Documentation: https://dataguru.cc/documentation/amazon-appstore/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/appstore`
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
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |
| `product_url` | string | yes | Provide the full Amazon Appstore app URL to scrape (MAS listing). |

## Response

Top-level fields: `title`, `asin`, `url`, `location`, `price`, `price_symbol`, `age_rating`, `cta`, `technical_details`, `size`, `version`, `minimum_operating_system`, `approximate_download_time`, `developer_name`, `developer_email`, `developer_more_apps_url`, `privacy_policy_url`, `privacy_summary`, `description`, `feature_bullets`, `permissions`, `main_image`, `screenshots`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "title": "string",
  "asin": "string",
  "url": "https://example.com/...",
  "location": "string",
  "price": "string",
  "price_symbol": "string",
  "age_rating": "string",
  "cta": "string",
  "technical_details": {},
  "size": "string",
  "version": "string",
  "minimum_operating_system": "string",
  "approximate_download_time": "string",
  "developer_name": "string",
  "developer_email": "user@example.com",
  "developer_more_apps_url": "https://example.com/...",
  "privacy_policy_url": "https://example.com/...",
  "privacy_summary": "string",
  "description": "string",
  "feature_bullets": [
    "string"
  ],
  "permissions": [
    "string"
  ],
  "main_image": "string",
  "screenshots": [
    "string"
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Appstore",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/appstore" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.amazon.com/Netflix-Inc/dp/B005ZXWMUS"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
