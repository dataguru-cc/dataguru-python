# Discord Server Details API: Python example

Scrape Discord server metadata, member counts, online users, description, and invite info.

A working Python example for the DataGuru **Discord Server Details API**, a Discord scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/discord-server/
- Documentation: https://dataguru.cc/documentation/discord-server/
- Endpoint: `POST https://api.dataguru.cc/api/v1/discord/server`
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
| `target` | string | yes | Discord server invite code, invite URL, or server vanity URL (e.g. midjourney) |

## Response

Top-level fields: `server_id`, `name`, `profile_url`, `invite_url`, `about`, `about_highlights`, `social_links`, `code_or_slug`, `icon_url`, `banner_url`, `splash_url`, `approximate_member_count`, `approximate_presence_count`, `scraped_at`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "server_id": "1234567890",
  "name": "string",
  "profile_url": "https://example.com/...",
  "invite_url": "https://example.com/...",
  "about": "string",
  "about_highlights": [
    "string"
  ],
  "social_links": [
    "https://example.com/..."
  ],
  "code_or_slug": "string",
  "icon_url": "https://example.com/...",
  "banner_url": "https://example.com/...",
  "splash_url": "https://example.com/...",
  "approximate_member_count": 0,
  "approximate_presence_count": 0,
  "scraped_at": "2026-01-01T12:00:00Z",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Discord Server Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/discord/server" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "midjourney"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
