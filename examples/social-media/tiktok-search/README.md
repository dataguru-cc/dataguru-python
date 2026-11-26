# TikTok Search API: Python example

Search TikTok for videos by keyword or hashtag with metrics, music details, and media URLs.

A working Python example for the DataGuru **TikTok Search API**, a TikTok scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tiktok-search/
- Documentation: https://dataguru.cc/documentation/tiktok-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tiktok/search`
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
| `limit` | integer | no | Number of video results to return. Default: `5`. |
| `query` | string | yes | Search keyword, hashtag or search URL (e.g. cooking or |

## Response

Top-level fields: `query`, `search_url`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "tiktok_search": {
    "query": "string",
    "search_url": "https://example.com/...",
    "total_results": 0,
    "results": [
      {
        "video_id": "1234567890",
        "video_url": "https://example.com/...",
        "description": "string",
        "created_at": "2026-01-01T12:00:00Z",
        "music_id": "1234567890",
        "music_title": "string",
        "music_author": "string",
        "music_url": "https://example.com/...",
        "duration": 0,
        "cover_image_url": "https://example.com/...",
        "dynamic_cover_url": "https://example.com/...",
        "download_url": "https://example.com/...",
        "play_url": "https://example.com/...",
        "view_count": 0,
        "like_count": 0,
        "comment_count": 0,
        "share_count": 0,
        "collect_save_count": 0
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TikTok Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tiktok/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "cooking"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
