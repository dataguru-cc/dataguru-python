# Product Hunt Leaderboard API: Python example

Scrape Product Hunt daily, yesterday, weekly, or monthly top product launches and leaderboards including rank, upvotes, comments, and topics.

A working Python example for the DataGuru **Product Hunt Leaderboard API**, a Product Hunt scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/producthunt-leaderboard/
- Documentation: https://dataguru.cc/documentation/producthunt-leaderboard/
- Endpoint: `POST https://api.dataguru.cc/api/v1/producthunt/leaderboard`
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
| `limit` | string | no | Maximum products to return per section Default: `5`. |
| `period` | string | no | Leaderboard time frame (day, yesterday, week, month, or all) Default: `all`. |

## Response

Top-level fields: `period`, `products`, `day`, `yesterday`, `week`, `month`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "period": "string",
  "products": [
    {
      "rank": 0,
      "product_name": "string",
      "tagline": "string",
      "topics": [
        "string"
      ],
      "total_upvote_count": 0,
      "comment_discussions_count": 0,
      "product_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/..."
    }
  ],
  "day": [
    {
      "rank": 0,
      "product_name": "string",
      "tagline": "string",
      "topics": [
        "string"
      ],
      "total_upvote_count": 0,
      "comment_discussions_count": 0,
      "product_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/..."
    }
  ],
  "yesterday": [
    {
      "rank": 0,
      "product_name": "string",
      "tagline": "string",
      "topics": [
        "string"
      ],
      "total_upvote_count": 0,
      "comment_discussions_count": 0,
      "product_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/..."
    }
  ],
  "week": [
    {
      "rank": 0,
      "product_name": "string",
      "tagline": "string",
      "topics": [
        "string"
      ],
      "total_upvote_count": 0,
      "comment_discussions_count": 0,
      "product_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/..."
    }
  ],
  "month": [
    {
      "rank": 0,
      "product_name": "string",
      "tagline": "string",
      "topics": [
        "string"
      ],
      "total_upvote_count": 0,
      "comment_discussions_count": 0,
      "product_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Product Hunt Leaderboard",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/producthunt/leaderboard" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
