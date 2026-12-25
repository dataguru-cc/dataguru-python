# Kick Streamer Profile API: Python example

Scrape Kick streamer profile including bio, follower count, verified badge, avatar, and social links.

A working Python example for the DataGuru **Kick Streamer Profile API**, a Kick scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kick-profile/
- Documentation: https://dataguru.cc/documentation/kick-profile/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/profile`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `username` | string | yes | Kick channel username or URL, e.g. xqc |

## Response

Top-level fields: `id`, `username`, `name`, `profile_url`, `profile_photo`, `banner`, `bio`, `followers`, `following`, `is_verified`, `is_banned`, `subscription_enabled`, `chatroom_id`, `is_live`, `stream`, `social_links`, `external_links`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "668",
  "username": "xqc",
  "name": "xQc",
  "profile_url": "https://kick.com/xqc",
  "profile_photo": "https://files.kick.com/images/user/676/profile_image/conversion/931b4e8f-5445-427c-bd82-b473530390cc-fullsize.webp",
  "banner": "https://files.kick.com/images/channel/668/banner_image/conversion/6fcf7418-df00-460b-9467-1fa95b8eb981-fullsize.jpg",
  "bio": "THE BEST AT ABSOLUTELY EVERYTHING. THE JUICER. LEADER OF THE JUICERS.",
  "followers": 1998420,
  "following": null,
  "is_verified": true,
  "is_banned": false,
  "subscription_enabled": true,
  "chatroom_id": 668,
  "is_live": false,
  "stream": null,
  "social_links": [
    {
      "platform": "twitter",
      "url": "https://twitter.com/xqc"
    },
    {
      "platform": "instagram",
      "url": "https://instagram.com/xqcow1/"
    },
    {
      "platform": "youtube",
      "url": "https://youtube.com/channel/UCmDTrq0LNgPodDOFZiSbsww"
    }
  ],
  "external_links": [
    "https://twitter.com/xqc",
    "https://instagram.com/xqcow1/",
    "https://youtube.com/channel/UCmDTrq0LNgPodDOFZiSbsww",
    "https://discord.gg/xqcow"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kick Streamer Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kick/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "xqc"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
