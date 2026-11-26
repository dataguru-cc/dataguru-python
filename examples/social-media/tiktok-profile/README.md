# TikTok Profile API: Python example

Get a public TikTok profile: username, name, bio, follower and following counts, likes, verification, stats and profile photo.

A working Python example for the DataGuru **TikTok Profile API**, a TikTok scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tiktok-profile/
- Documentation: https://dataguru.cc/documentation/tiktok-profile/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/profile`
- Price: $0.0009 per successful request ($0.90 per 1,000). New accounts get $1.00 of free credit.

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
| `profile_url` | string | yes | Public TikTok profile URL or username, e.g. https://www.tiktok.com/@tiktok |

## Response

Top-level fields: `id`, `short_id`, `username`, `nickname`, `profile_url`, `bio`, `security_user_id`, `avatar`, `verified`, `private_account`, `is_secret`, `is_commerce_account`, `commerce_category`, `is_seller`, `is_organization`, `is_ad_virtual`, `is_embed_banned`, `ftc`, `bio_link`, `region`, `language`, `created_at`, `created_at_iso`, `username_last_changed_at`, `nickname_last_changed_at`, `followers`, `following`, `likes`, `video_count`, `digg_count`, `friend_count`, `duet_setting`, `stitch_setting`, `comment_setting`, `download_setting`, `following_visibility`, `open_favorite`, `relation`, `profile_tabs`, `is_live`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "1234567890",
  "short_id": "1234567890",
  "username": "string",
  "nickname": "string",
  "profile_url": "https://example.com/...",
  "bio": "string",
  "security_user_id": "1234567890",
  "avatar": "string",
  "verified": false,
  "private_account": false,
  "is_secret": false,
  "is_commerce_account": false,
  "commerce_category": "string",
  "is_seller": false,
  "is_organization": false,
  "is_ad_virtual": false,
  "is_embed_banned": false,
  "ftc": false,
  "bio_link": "https://example.com/...",
  "region": "string",
  "language": "string",
  "created_at": 0,
  "created_at_iso": "string",
  "username_last_changed_at": 0,
  "nickname_last_changed_at": 0,
  "followers": 0,
  "following": 0,
  "likes": 0,
  "video_count": 0,
  "digg_count": 0,
  "friend_count": 0,
  "duet_setting": 0,
  "stitch_setting": 0,
  "comment_setting": 0,
  "download_setting": 0,
  "following_visibility": 0,
  "open_favorite": false,
  "relation": 0,
  "profile_tabs": {
    "music": false,
    "questions": false,
    "playlists": false,
    "can_expand_playlist": false
  },
  "is_live": false,
  "room_id": "1234567890",
  "recommend_reason": "string",
  "canonical_url": "https://example.com/...",
  "share_title": "string",
  "share_description": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TikTok Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tiktok/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://www.tiktok.com/@tiktok"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
