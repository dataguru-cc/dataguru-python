# Twitch Live Stream API: Python example

Scrape live stream status, stream title, game/category, viewer count, and uptime on Twitch.

A working Python example for the DataGuru **Twitch Live Stream API**, a Twitch scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/twitch-stream/
- Documentation: https://dataguru.cc/documentation/twitch-stream/
- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/stream`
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
| `username` | string | no | Twitch username or omit to browse top active streams |

## Response

Top-level fields: `is_live`, `username`, `name`, `message`, `stream`, `last_broadcast`, `broadcaster`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "is_live": false,
  "username": "string",
  "name": "string",
  "message": "string",
  "stream": {
    "id": "1234567890",
    "title": "string",
    "game": "string",
    "viewers": 0,
    "started_at": "2026-01-01T12:00:00Z",
    "language": "string",
    "tags": [
      "string"
    ],
    "stream_url": "https://example.com/...",
    "embed_url": "https://example.com/...",
    "thumbnail": "https://example.com/..."
  },
  "last_broadcast": {
    "id": "1234567890",
    "title": "string",
    "game": "string",
    "started_at": "2026-01-01T12:00:00Z",
    "url": "https://example.com/..."
  },
  "broadcaster": {
    "id": "1234567890",
    "username": "string",
    "name": "string",
    "profile_url": "https://example.com/...",
    "profile_photo": "https://example.com/...",
    "banner": "https://example.com/...",
    "bio": "string",
    "followers": 0,
    "is_partner": false,
    "is_affiliate": false
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Twitch Live Stream",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/twitch/stream" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
