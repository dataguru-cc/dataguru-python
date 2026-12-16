# X (Twitter) Search API: Python example

Search X (Twitter) posts and accounts by keyword or query.

A working Python example for the DataGuru **X (Twitter) Search API**, a X (Twitter) scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/x-search/
- Documentation: https://dataguru.cc/documentation/x-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/x/search`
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
| `limit` | integer | no | Maximum number of search results to return (1-50). Default: `5`. |
| `query` | string | yes | Search query or topic, e.g. "openai" or "AI". |

## Response

Top-level fields: `query`, `search_url`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "x_search": {
    "query": "openai",
    "search_url": "https://x.com/search?q=openai",
    "total_results": 5,
    "results": [
      {
        "post_id": "2132557293476823050",
        "post_url": "https://x.com/OpenAI/status/2132557293476823050",
        "author_username": "OpenAI",
        "author_name": "OpenAI",
        "author_id": "",
        "author_profile_image": "",
        "text": "Pinned OpenAI @OpenAI 17h You speak. Skydive does.\n\nIntroducing Skydive in ChatGPT: a whole new way of using your computer. Just tell it what you want, by speaking or typing, and watch it happen at lightning speed.\n\nRolling out today in the ChatGPT desktop app for macOS to Pro users outside the EEA, UK, and Switzerland, and Business Premium users everywhere. 00:00 4.4K 22K 104K 25M",
        "embedded_hashtags": [],
        "create_time": "2026-12-14T20:12:47Z",
        "reply_count": 4400,
        "retweet_count": 22000,
        "like_count": 104000,
        "quote_count": null,
        "view_count": 25000000,
        "save_count": null,
        "is_retweet": false,
        "is_pinned": false
      },
      {
        "post_id": "2132612939320553826",
        "post_url": "https://x.com/OpenAI/status/2132612939320553826",
        "author_username": "OpenAI",
        "author_name": "OpenAI",
        "author_id": "",
        "author_profile_image": "",
        "text": "OpenAI @OpenAI 14h Preserving human understanding is essential to keeping people in control of technology. It’s also a goal in its own right.\n\nWe’re sharing our current thinking on the limits human understanding should place on AI capabilities. This includes the steps we’re taking to make models’ Show more Preserving human understanding in the age of superintelligence From openai.com 396 795 4.7K…",
        "embedded_hashtags": [],
        "create_time": "2026-12-14T23:12:47Z",
        "reply_count": 396,
        "retweet_count": 795,
        "like_count": 4700,
        "quote_count": null,
        "view_count": 839000,
        "save_count": null,
        "is_retweet": false,
        "is_pinned": false
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "X (Twitter) Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/x/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "openai"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
