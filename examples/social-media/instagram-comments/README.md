# Instagram Comments API: Python example

Get the public comments on an Instagram post or reel.

A working Python example for the DataGuru **Instagram Comments API**, a Instagram scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/instagram-comments/
- Documentation: https://dataguru.cc/documentation/instagram-comments/
- Endpoint: `POST https://api.dataguru.cc/api/v1/instagram/comments`
- Price: $0.001 per successful request ($1.00 per 1,000). New accounts get $1.00 of free credit.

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
| `max_comments` | integer | no | Maximum number of comments to return (1-500). Default: `50`. |
| `post_url` | string | yes | Public post or reel URL, e.g. https://www.instagram.com/p/SHORTCODE/ |

## Response

Top-level fields: `post`, `account`, `comments`, `comments_count`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "post": {
    "url": "https://example.com/...",
    "shortcode": "string",
    "caption": "string",
    "mediaId": "1234567890",
    "like_count": 0,
    "comment_count": 0,
    "media_type": 0,
    "taken_at": 0,
    "taken_at_iso": "string"
  },
  "account": {
    "username": "string",
    "userId": "1234567890",
    "profileUrl": "https://example.com/...",
    "profilePic": "string",
    "is_verified": false
  },
  "comments": [
    {
      "id": "1234567890",
      "text": "string",
      "created_at": 0,
      "created_at_iso": "string",
      "like_count": 0,
      "reply_count": 0,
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
  "comments_count": 0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Instagram Comments",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/instagram/comments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.instagram.com/p/Dfc1mYxFevS/"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
