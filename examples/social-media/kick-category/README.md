# Kick Category Directory API: Python example

Scrape top live channels, viewer counts, and tags for a specific category on Kick.

A working Python example for the DataGuru **Kick Category Directory API**, a Kick scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kick-category/
- Documentation: https://dataguru.cc/documentation/kick-category/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/category`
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
| `category_slug` | string | yes | Category slug as in URL, e.g. grand-theft-auto-v, just-chatting |

## Response

Top-level fields: `category`, `scraped_at`, `live_streams_count`, `total_viewers`, `streams`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "category": {
    "id": "1234567890",
    "name": "string",
    "slug": "string",
    "url": "https://example.com/...",
    "banner": "https://example.com/...",
    "description": "string",
    "tags": [
      "string"
    ],
    "followers_count": 0
  },
  "scraped_at": "2026-01-01T12:00:00Z",
  "live_streams_count": 0,
  "total_viewers": 0,
  "streams": [
    {
      "rank": 0,
      "stream_id": "1234567890",
      "title": "string",
      "username": "string",
      "broadcaster_name": "string",
      "viewers": 0,
      "started_at": "2026-01-01T12:00:00Z",
      "language": "string",
      "tags": [
        "string"
      ],
      "stream_url": "https://example.com/...",
      "thumbnail": "https://example.com/...",
      "profile_photo": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kick Category Directory",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kick/category" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_slug": "grand-theft-auto-v"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
