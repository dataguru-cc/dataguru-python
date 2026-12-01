# Apple App Store Search API: Python example

Search the Apple App Store by keyword and scrape app results including bundle ID, title, developer, ratings, pricing, screenshots, and promo videos.

A working Python example for the DataGuru **Apple App Store Search API**, a Apple App Store scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/applestore-search/
- Documentation: https://dataguru.cc/documentation/applestore-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/applestore/search`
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
| `country` | string | no | Two-letter App Store country code (e.g. us, gb) Default: `us`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `platform` | string | no | Target Apple platform (iphone, ipad, mac) Default: `iphone`. |
| `query` | string | yes | Search query term (e.g. notion, minecraft) or full Apple App Store search URL |

## Response

Top-level fields: `search_query`, `country`, `platform`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_query": "string",
  "country": "string",
  "platform": "string",
  "total_results": 0,
  "results": [
    {
      "position": 0,
      "app_store_id": "1234567890",
      "app_bundle_id": "1234567890",
      "app_title": "string",
      "subtitle": "string",
      "developer_name": "string",
      "app_url": "https://example.com/...",
      "app_icon_url": "https://example.com/...",
      "star_rating": 0.0,
      "rating_count": "string",
      "content_age_rating": "string",
      "is_editors_choice": false,
      "price": {
        "model": "string",
        "display_price": "string",
        "is_free": false,
        "has_in_app_purchases": false
      },
      "editorial_tagline": "string",
      "preview_screenshots": [
        "string"
      ],
      "video_promo_link": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Apple App Store Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/applestore/search" \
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
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
