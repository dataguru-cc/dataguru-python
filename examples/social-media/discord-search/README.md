# Discord Server Search API: Python example

Search public Discord servers and communities by keyword.

A working Python example for the DataGuru **Discord Server Search API**, a Discord scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/discord-search/
- Documentation: https://dataguru.cc/documentation/discord-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/discord/search`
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
| `limit` | integer | no | Max number of servers to return Default: `25`. |
| `query` | string | yes | Search term or community keyword, e.g. gaming |

## Response

Top-level fields: `query`, `category`, `search_url`, `total_results`, `scraped_at`, `servers`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "category": "string",
  "search_url": "https://example.com/...",
  "total_results": 0,
  "scraped_at": "2026-01-01T12:00:00Z",
  "servers": [
    {
      "rank": 0,
      "server_id": "1234567890",
      "name": "string",
      "profile_url": "https://example.com/...",
      "invite_url": "https://example.com/...",
      "about": "string",
      "about_highlights": [
        "string"
      ],
      "approximate_online": 0,
      "approximate_members": 0,
      "icon_url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Discord Server Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/discord/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "gaming"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
