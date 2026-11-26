# Instagram Post API: Python example

Get the details of a public Instagram post or reel: caption, hashtags, tagged users, media and engagement.

A working Python example for the DataGuru **Instagram Post API**, a Instagram scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/instagram-post/
- Documentation: https://dataguru.cc/documentation/instagram-post/
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/post`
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
| `post_url` | string | yes | Public post or reel URL, e.g. https://www.instagram.com/p/SHORTCODE/ |

## Response

Top-level fields: `post`, `account`, `comments`, `comments_page_info`, `relatedPosts`, `alternateUrls`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "post": {
    "url": "https://example.com/...",
    "shortcode": "string",
    "image": "string",
    "title": "string",
    "caption": "string",
    "description": "string",
    "mediaId": "1234567890",
    "taken_at": 0,
    "taken_at_iso": "string",
    "like_count": 0,
    "comment_count": 0
  },
  "account": {
    "username": "string",
    "userId": "1234567890",
    "profileUrl": "https://example.com/...",
    "profilePic": "string"
  },
  "comments": [
    {
      "id": "1234567890",
      "text": "string",
      "created_at": 0,
      "created_at_iso": "string",
      "like_count": 0,
      "parent_comment_id": "1234567890",
      "user": {
        "id": "1234567890",
        "username": "string",
        "full_name": "string",
        "profile_pic_url": "https://example.com/...",
        "is_verified": false
      }
    }
  ],
  "comments_page_info": {
    "end_cursor": "string",
    "has_next_page": false,
    "has_previous_page": false,
    "start_cursor": "string"
  },
  "relatedPosts": [
    {
      "shortcode": "string",
      "mediaId": "1234567890",
      "media_type": 0,
      "url": "https://example.com/...",
      "thumbnail_url": "https://example.com/...",
      "caption": "string",
      "like_count": 0,
      "comment_count": 0,
      "view_count": 0,
      "taken_at": 0,
      "taken_at_iso": "string",
      "owner": {
        "id": "1234567890",
        "username": "string",
        "is_verified": false,
        "profile_pic_url": "https://example.com/..."
      }
    }
  ],
  "alternateUrls": [
    {
      "lang": "string",
      "url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.instagram.com/p/Dfc1mYxFevS/"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
