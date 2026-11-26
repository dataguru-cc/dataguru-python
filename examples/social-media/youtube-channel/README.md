# YouTube Channel Details API: Python example

Scrape YouTube channel metadata, subscriber count, total video count, description, and links.

A working Python example for the DataGuru **YouTube Channel Details API**, a YouTube scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/youtube-channel/
- Documentation: https://dataguru.cc/documentation/youtube-channel/
- Endpoint: `POST https://api.dataguru.cc/api/v1/youtube/channel`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `target` | string | yes | YouTube channel URL or @handle |

## Response

Top-level fields: `about`, `channel`, `highlighted_video`, `videos_sections`, `shorts_sections`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "about": {
    "description": "string",
    "subscribers": "string",
    "subscribers_extracted": 0,
    "videos": "string",
    "views": "string",
    "joined_date_text": "string",
    "joined_date": "2026-01-01T12:00:00Z",
    "links": [
      "string"
    ]
  },
  "channel": {
    "handle": "string",
    "id": "1234567890",
    "title": "string",
    "subscribers": "string",
    "videos": "string",
    "description": "string",
    "keywords": "string",
    "available_countries": [
      "string"
    ],
    "tags": [
      "string"
    ],
    "facebook_profile_id": "1234567890",
    "first_link": "https://example.com/...",
    "is_family_safe": false,
    "avatar": "string",
    "banner": "string"
  },
  "highlighted_video": {
    "id": "1234567890",
    "title": "string",
    "link": "https://example.com/...",
    "description": "string",
    "external_links": [
      "string"
    ],
    "views": "string",
    "published_time": "string"
  },
  "videos_sections": [
    {
      "section_title": "string",
      "videos": [
        "string"
      ]
    }
  ],
  "shorts_sections": [
    {
      "section_title": "string",
      "videos": [
        "string"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "YouTube Channel Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/youtube/channel" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "@MrBeast"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
