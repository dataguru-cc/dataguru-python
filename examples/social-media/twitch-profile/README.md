# Twitch Channel Profile API: Python example

Scrape Twitch streamer channel info, follower count, bio, social links, and broadcaster status.

A working Python example for the DataGuru **Twitch Channel Profile API**, a Twitch scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/twitch-profile/
- Documentation: https://dataguru.cc/documentation/twitch-profile/
- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/profile`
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
| `username` | string | yes | Twitch channel username or URL, e.g. ninja |

## Response

Top-level fields: `id`, `username`, `name`, `profile_url`, `profile_photo`, `banner`, `bio`, `followers`, `following`, `is_partner`, `is_affiliate`, `is_live`, `stream`, `last_broadcast`, `last_broadcast_url`, `color_hex`, `counts`, `external_links`, `social_links`, `panels`, `videos`, `clips`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "1234567890",
  "username": "string",
  "name": "string",
  "profile_url": "https://example.com/...",
  "profile_photo": "https://example.com/...",
  "banner": "https://example.com/...",
  "bio": "string",
  "followers": 0,
  "following": 0,
  "is_partner": false,
  "is_affiliate": false,
  "is_live": false,
  "stream": {
    "id": "1234567890",
    "title": "string",
    "viewers": 0,
    "started_at": "2026-01-01T12:00:00Z",
    "game": "string"
  },
  "last_broadcast": {
    "id": "1234567890",
    "title": "string",
    "game": "string",
    "started_at": "2026-01-01T12:00:00Z",
    "url": "https://example.com/...",
    "is_mature": false
  },
  "last_broadcast_url": "https://example.com/...",
  "color_hex": "string",
  "counts": {
    "followers": 0,
    "following": 0,
    "videos_posted": 0,
    "clips_posted": 0
  },
  "external_links": [
    "string"
  ],
  "social_links": [
    {
      "platform": "string",
      "title": "string",
      "url": "https://example.com/..."
    }
  ],
  "panels": [
    {
      "id": "1234567890",
      "title": "string",
      "description": "string",
      "link_url": "https://example.com/...",
      "image_url": "https://example.com/..."
    }
  ],
  "videos": [
    {
      "id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "views": 0,
      "duration": 0,
      "published_at": "2026-01-01T12:00:00Z",
      "thumbnail": "string"
    }
  ],
  "clips": [
    {
      "id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "views": 0,
      "duration": 0.0,
      "created_at": "2026-01-01T12:00:00Z",
      "game": "string",
      "thumbnail": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Twitch Channel Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/twitch/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "ninja"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
