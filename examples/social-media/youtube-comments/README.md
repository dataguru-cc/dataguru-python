# YouTube Video Comments API: Python example

Extract top comments, author usernames, upvote counts, and replies from a YouTube video.

A working Python example for the DataGuru **YouTube Video Comments API**, a YouTube scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/youtube-comments/
- Documentation: https://dataguru.cc/documentation/youtube-comments/
- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/comments`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Number of comments to return Default: `20`. |
| `video_url` | string | yes | YouTube video URL |

## Response

Top-level fields: `comment_id`, `link`, `channel`, `published_date`, `text`, `likes`, `replies`, `replies_next_page_token`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "comments": [
    {
      "comment_id": "1234567890",
      "link": "https://example.com/...",
      "channel": {
        "id": "1234567890",
        "handle": "string",
        "link": "https://example.com/...",
        "thumbnail": "string"
      },
      "published_date": "2026-01-01T12:00:00Z",
      "text": "string",
      "likes": "string",
      "replies": "string",
      "replies_next_page_token": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "YouTube Video Comments",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/youtube/comments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ", "limit": 10}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
