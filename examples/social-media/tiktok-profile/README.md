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
  "id": "107955",
  "short_id": null,
  "username": "tiktok",
  "nickname": "TikTok",
  "profile_url": "https://www.tiktok.com/@tiktok",
  "bio": "Your next discovery is waiting on TikTok.",
  "security_user_id": "MS4wLjABAAAAv7iSuuXDJGDvJkmH_vz1qkDZYo1apxgzaxdBSeIuPiM",
  "avatar": "https://p19-common-sign.tiktokcdn-us.com/tos-useast5-avt-0068-tx/ba67b11de451691939223e9d978e613a~tplv-tiktokx-cropcenter:1080:1080.jpeg?dr=9640&refresh_token=e50c5741&x-expires=1797512400&x-signature=BpkysnqVN5VB4dlc8ZO%2BrpZNW8k%3D&t=4d5b0474&ps=13740610&shp=a5d48078&shcp=81f88b70&idc=useast5",
  "verified": true,
  "private_account": false,
  "is_secret": false,
  "is_commerce_account": true,
  "commerce_category": "Others",
  "is_seller": false,
  "is_organization": true,
  "is_ad_virtual": false,
  "is_embed_banned": false,
  "ftc": false,
  "bio_link": null,
  "region": null,
  "language": "en",
  "created_at": 1425144149,
  "created_at_iso": "2015-02-28T17:22:29.000Z",
  "username_last_changed_at": null,
  "nickname_last_changed_at": 1638559600,
  "followers": 97916313,
  "following": 2,
  "likes": 472493514,
  "video_count": 1524,
  "digg_count": 0,
  "friend_count": 2,
  "duet_setting": 0,
  "stitch_setting": 0,
  "comment_setting": 0,
  "download_setting": 0,
  "following_visibility": 1,
  "open_favorite": false,
  "relation": 0,
  "profile_tabs": {
    "music": false,
    "questions": true,
    "playlists": true,
    "can_expand_playlist": true
  },
  "is_live": false,
  "room_id": null,
  "recommend_reason": null,
  "canonical_url": "https://www.tiktok.com/@tiktok",
  "share_title": "TikTok on TikTok",
  "share_description": "@tiktok 97.9m Followers, 2 Following, 472.5m Likes - Watch awesome short videos created by TikTok",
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
