# Instagram Profile API: Python example

Get a public Instagram profile: name, bio, link, follower and following counts and more.

A working Python example for the DataGuru **Instagram Profile API**, a Instagram scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/instagram-profile/
- Documentation: https://dataguru.cc/documentation/instagram-profile/
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/profile`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `profile_url` | string | yes | Public profile URL, e.g. https://www.instagram.com/nasa/ |

## Response

Top-level fields: `username`, `profile_id`, `full_name`, `bio`, `followers_count`, `following_count`, `bio_links`, `profile_pic_url`, `profile_pic_url_hd`, `is_private`, `is_verified`, `is_business_account`, `is_professional_account`, `is_supervision_enabled`, `is_supervised_by_viewer`, `is_supervised_user`, `is_joined_recently`, `business_email`, `business_phone_number`, `business_category_name`, `overall_category_name`, `category_enum`, `category_name`, `pinned_channels_list_count`, `highlight_reel_count`, `video_timeline`, `related_profiles`, `owner_to_timeline_media`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "username": "string",
  "profile_id": "1234567890",
  "full_name": "string",
  "bio": "string",
  "followers_count": 0,
  "following_count": 0,
  "bio_links": [
    {
      "image_url": "https://example.com/...",
      "is_pinned": false,
      "link_id": "1234567890",
      "link_type": "string",
      "lynx_url": "https://example.com/...",
      "media_accent_color_hex": "string",
      "media_type": "string",
      "title": "string",
      "url": "https://example.com/...",
      "creation_source": "string"
    }
  ],
  "profile_pic_url": "https://example.com/...",
  "profile_pic_url_hd": "https://example.com/...",
  "is_private": false,
  "is_verified": false,
  "is_business_account": false,
  "is_professional_account": false,
  "is_supervision_enabled": false,
  "is_supervised_by_viewer": false,
  "is_supervised_user": false,
  "is_joined_recently": false,
  "business_email": "user@example.com",
  "business_phone_number": "string",
  "business_category_name": "string",
  "overall_category_name": "string",
  "category_enum": "string",
  "category_name": "string",
  "pinned_channels_list_count": 0,
  "highlight_reel_count": 0,
  "video_timeline": {
    "count": 0,
    "videos": [
      {}
    ]
  },
  "related_profiles": [
    {}
  ],
  "owner_to_timeline_media": {
    "count": 0,
    "media": [
      {
        "id": "1234567890",
        "shortcode": "string",
        "type": "string",
        "product_type": "string",
        "url": "https://example.com/...",
        "caption": "string",
        "hashtags": [
          "string"
        ],
        "dimensions": {
          "width": 0,
          "height": 0
        },
        "display_url": "https://example.com/...",
        "images": [
          {}
        ],
        "owner": {
          "id": "1234567890",
          "username": "string"
        },
        "is_video": false,
        "has_audio": false,
        "video_url": "https://example.com/...",
        "comment": "string",
        "likes": 0,
        "preview_likes": 0,
        "video_view_count": 0,
        "thumbnail": "string",
        "timestamp": 0,
        "timestamp_source": "string",
        "taken_at_iso": "string"
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://www.instagram.com/nasa/"}'
```

## Related APIs

- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
