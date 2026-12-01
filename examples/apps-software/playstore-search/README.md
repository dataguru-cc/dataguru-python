# Google Play Store Search API: Python example

Search the Google Play Store by keyword and scrape app results including package ID, title, developer, category, ratings, downloads, pricing, screenshots, and promo video.

A working Python example for the DataGuru **Google Play Store Search API**, a Google Play scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/playstore-search/
- Documentation: https://dataguru.cc/documentation/playstore-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/playstore/search`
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
| `country` | string | no | Two-letter Google Play country code (e.g. US, GB) Default: `US`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `language` | string | no | Language code (e.g. en, es) Default: `en`. |
| `query` | string | yes | Search query term (e.g. notion, minecraft) or full Google Play search URL |

## Response

Top-level fields: `search_query`, `country`, `language`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_query": "string",
  "country": "string",
  "language": "string",
  "total_results": 0,
  "results": [
    {
      "position": 0,
      "app_bundle_id": "1234567890",
      "app_title": "string",
      "subtitle": "string",
      "developer_name": "string",
      "category_genre": "string",
      "app_url": "https://example.com/...",
      "app_icon_url": "https://example.com/...",
      "star_rating": 0.0,
      "download_bracket": "string",
      "content_age_rating": "string",
      "price": {
        "model": "string",
        "display_price": "string",
        "paid_price": 0.0,
        "currency": "USD",
        "is_free": false,
        "has_in_app_purchases": false
      },
      "preview_screenshots": [
        "string"
      ],
      "video_promo_link": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Play Store Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/playstore/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "notion"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
