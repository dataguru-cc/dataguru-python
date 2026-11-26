# Reddit Post API: Python example

Scrape Reddit posts, subreddits, user profiles and listing pages with metrics, flairs, and metadata.

A working Python example for the DataGuru **Reddit Post API**, a Reddit scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/reddit-post/
- Documentation: https://dataguru.cc/documentation/reddit-post/
- Endpoint: `POST https://api.dataguru.cc/api/v1/reddit/post`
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
| `limit` | integer | no | Maximum number of posts to return for listing/feed pages. Default: `10`. |
| `url` | string | yes | Reddit post, subreddit, or user profile URL / path (e.g. https://www.reddit.com/r/webdev/comments/1xaevy8/...) |

## Response

Top-level fields: `post_id`, `title`, `self_text_markdown`, `subreddit_name`, `author_username`, `upvote_score`, `upvote_ratio_pct`, `total_comments`, `url_link_domain`, `crosspost_count`, `post_flair`, `spoiler`, `nsfw`, `pinned_stickied`, `post_type`, `created_timestamp`, `post_url`, `content_url`, `subreddit_id`, `author_id`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "posts_and_subreddits": {
    "post_id": "1234567890",
    "title": "string",
    "self_text_markdown": "string",
    "subreddit_name": "string",
    "author_username": "string",
    "upvote_score": 0,
    "upvote_ratio_pct": 0,
    "total_comments": 0,
    "url_link_domain": "https://example.com/...",
    "crosspost_count": 0,
    "post_flair": "string",
    "spoiler": false,
    "nsfw": false,
    "pinned_stickied": false,
    "post_type": "string",
    "created_timestamp": "2026-01-01T12:00:00Z",
    "post_url": "https://example.com/...",
    "content_url": "https://example.com/...",
    "subreddit_id": "1234567890",
    "author_id": "1234567890"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Reddit Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/reddit/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.reddit.com/r/webdev/"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Comments](../../social-media/reddit-comments/) (https://dataguru.cc/apis/reddit-comments/)
