# TikTok Post API: Python example

Get details of a public TikTok post/video: caption, creator, video download links, music, views, likes, shares and bookmarks.

A working Python example for the DataGuru **TikTok Post API**, a TikTok scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tiktok-post/
- Documentation: https://dataguru.cc/documentation/tiktok-post/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/post`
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
| `post_url` | string | yes | Public TikTok post or video URL, e.g. https://www.tiktok.com/@tiktok/video/7299103344556677 |

## Response

Top-level fields: `id`, `canonical_url`, `description`, `created_at`, `created_at_unix`, `schedule_time`, `location_created`, `index_enabled`, `text_language`, `is_advertisement`, `is_ai_generated_content`, `ai_generated_content_description`, `secret`, `private_item`, `for_friend`, `original_item`, `official_item`, `take_down`, `digged`, `collected`, `duet_enabled`, `stitch_enabled`, `item_comment_status`, `backend_type`, `content_desc`, `is_content_classified`, `content_classification_reason`, `stats`, `author`, `videos_and_audio`, `video`, `music`, `repost`, `hashtags`, `mentions`, `stickers_on_item`, `effect_stickers`, `anchors`, `warn_info`, `app_context`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "1234567890",
  "canonical_url": "https://example.com/...",
  "description": "string",
  "created_at": "2026-01-01T12:00:00Z",
  "created_at_unix": 0,
  "schedule_time": 0,
  "location_created": "string",
  "index_enabled": false,
  "text_language": "string",
  "is_advertisement": false,
  "is_ai_generated_content": false,
  "ai_generated_content_description": "string",
  "secret": false,
  "private_item": false,
  "for_friend": false,
  "original_item": false,
  "official_item": false,
  "take_down": 0,
  "digged": false,
  "collected": false,
  "duet_enabled": false,
  "stitch_enabled": false,
  "item_comment_status": 0,
  "backend_type": "string",
  "content_desc": "string",
  "is_content_classified": false,
  "content_classification_reason": "string",
  "stats": {
    "likes": 0,
    "comments": 0,
    "shares": 0,
    "plays": 0,
    "bookmarks": 0,
    "reposts": 0
  },
  "author": {
    "id": "1234567890",
    "username": "string",
    "nickname": "string",
    "signature": "string",
    "avatar": "string",
    "verified": false,
    "secret": false,
    "private_account": false,
    "open_favorite": false,
    "comment_setting": 0,
    "duet_setting": 0,
    "stitch_setting": 0,
    "room_id": "1234567890",
    "unique_id_modify_time": 0,
    "nickname_modify_time": 0,
    "created_at": "2026-01-01T12:00:00Z",
    "created_at_unix": 0,
    "stats": {
      "followers": 0,
      "following": 0,
      "likes": 0,
      "videos": 0,
      "digg_count": 0,
      "friends": 0
    }
  },
  "videos_and_audio": {
    "video_id": "1234567890",
    "video_url": "https://example.com/...",
    "music_id": "1234567890",
    "music_title": "string",
    "music_author": "string",
    "music_url": "https://example.com/...",
    "duration": 0,
    "cover_image_url": "https://example.com/...",
    "dynamic_cover_url": "https://example.com/...",
    "download_url": "https://example.com/...",
    "play_url": "https://example.com/..."
  },
  "video": {
    "id": "1234567890",
    "height": 0,
    "width": 0,
    "duration": 0,
    "ratio": "string",
    "cover": "string",
    "origin_cover": "string",
    "dynamic_cover": "string",
    "play_url": "https://example.com/...",
    "download_url": "https://example.com/...",
    "format": "string",
    "bitrate": 0,
    "codec_type": "string",
    "definition": "string",
    "volume_info": {
      "loudness": 0.0,
      "peak": 0.0
    }
  },
  "music": {
    "id": "1234567890",
    "title": "string",
    "author": "string",
    "album": "string",
    "duration": 0,
    "cover": "string",
    "play_url": "https://example.com/...",
    "original": false,
    "precise_duration": {
      "precise_duration": 0.0,
      "precise_shoot_duration": 0.0,
      "precise_audition_duration": 0.0,
      "precise_video_duration": 0.0
    }
  },
  "repost": {
    "can_repost": false
  },
  "hashtags": [
    {
      "id": "1234567890",
      "title": "string",
      "url": "https://example.com/..."
    }
  ],
  "mentions": [
    {
      "id": "1234567890",
      "username": "string",
      "security_user_id": "1234567890"
    }
  ],
  "stickers_on_item": [
    {
      "stickerText": [
        "string"
      ],
      "stickerType": 0
    }
  ],
  "effect_stickers": [
    "string"
  ],
  "anchors": [
    "string"
  ],
  "warn_info": [
    "string"
  ],
  "app_context": {
    "language": "string",
    "region": "string",
    "request_id": "1234567890",
    "cluster_region": "string"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TikTok Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tiktok/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.tiktok.com/@khaby.lame/video/7681719358225239326"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
