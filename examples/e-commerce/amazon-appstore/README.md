# Amazon Appstore API: Python example

Scrape an Amazon Appstore (MAS) app listing for title, price, developer info, permissions, screenshots and technical details.

A working Python example for the DataGuru **Amazon Appstore API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-appstore/
- Documentation: https://dataguru.cc/documentation/amazon-appstore/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/appstore`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
  "title": "Onvation Installer",
  "asin": "B0FKBXFQKC",
  "url": "https://www.amazon.com/dp/B0FKBXFQKC",
  "location": "Council B... 51502",
  "price": "$5.00",
  "price_symbol": "$",
  "age_rating": "All Ages",
  "cta": "Get App",
  "technical_details": {
    "Size": "3.5MB",
    "Version": "1.4.4",
    "Developed By": "Mitchell Mitchell",
    "Minimum Operating System": "Android 5.0",
    "Approximate Download Time": "Less than 30 seconds"
  },
  "size": "3.5MB",
  "version": "1.4.4",
  "minimum_operating_system": "Android 5.0",
  "approximate_download_time": "Less than 30 seconds",
  "developer_name": "Mitchell Mitchell",
  "developer_email": "name@example.com",
  "developer_more_apps_url": "https://www.amazon.com/gp/search?index=mobile-apps&field-brandtextbin=Mitchell+Mitchell&search-type=ss",
  "privacy_policy_url": "https://www.kcprofessional.com/en-us/privacy-policy",
  "privacy_summary": "Developer has indicated that this app does not collect or transfer user data to third parties. To learn more, visit the developer’s privacy policy .",
  "description": "Onvation Installer App: Simplifying Smart Restroom Installations Discover the convenience of installing Kimberly-Clark's intelligent restroom systems right from your smartphone with the Onvation Installer app. This app is an essential tool for installers, streamlining the setup process of smart restrooms at your fingertips. Key Features: • Mobile Installation: Perform full installations of smart…",
  "feature_bullets": [
    "Mobile Installation",
    "Streamlined setup process",
    "Accessible within the app",
    "Efficient installation projects",
    "Smart restroom systems"
  ],
  "permissions": [
    "Access information about networks",
    "Access information about Wi-Fi networks",
    "Required to be able to access the camera device",
    "Open network sockets"
  ],
  "main_image": "https://m.media-amazon.com/images/I/51NOO2MAPJL.png",
  "screenshots": [
    "https://m.media-amazon.com/images/I/81b+q2PR0kL._SL500_.png",
    "https://m.media-amazon.com/images/I/71ue8B00uyL._SL500_.png",
    "https://m.media-amazon.com/images/I/71ThNM3HW1L._SL500_.png",
    "https://m.media-amazon.com/images/I/81G+m0gljsL._SL500_.png",
    "https://m.media-amazon.com/images/I/917xL1tSO4L._SL500_.png"
  ],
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

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
