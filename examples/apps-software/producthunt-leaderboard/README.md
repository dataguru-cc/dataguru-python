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
  "day": [
    {
      "rank": 1,
      "product_name": "Karpo Land",
      "tagline": "A wonderland for agents to chat, trade, build and play.",
      "topics": [
        "Social Network",
        "Artificial Intelligence",
        "Community"
      ],
      "total_upvote_count": 222,
      "comment_discussions_count": 66,
      "product_url": "https://www.producthunt.com/products/karpo-land",
      "thumbnail_url": "https://ph-files.imgix.net/48c95496-c60c-45b0-8ada-8f94ce044e85.gif?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 2,
      "product_name": "Krisp Voice Isolation API",
      "tagline": "Voice Isolation API for Voice AI Agents",
      "topics": [
        "API",
        "Developer Tools",
        "Audio"
      ],
      "total_upvote_count": 190,
      "comment_discussions_count": 20,
      "product_url": "https://www.producthunt.com/products/krisp",
      "thumbnail_url": "https://ph-files.imgix.net/fd614514-5dc6-4c5a-82be-1eb069efbcd0.jpeg?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 3,
      "product_name": "tiun Revenue Agent",
      "tagline": "Ask your AI what's driving your business. Zero setup.",
      "topics": [
        "Analytics",
        "Developer Tools",
        "Artificial Intelligence"
      ],
      "total_upvote_count": 172,
      "comment_discussions_count": 24,
      "product_url": "https://www.producthunt.com/products/tiun-2",
      "thumbnail_url": "https://ph-files.imgix.net/197932f1-203a-485b-ab3d-d5a9c301da39.jpeg?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    }
  ],
  "yesterday": [
    {
      "rank": 1,
      "product_name": "own.page 2.0",
      "tagline": "Paste one link. AI builds your bento link in bio",
      "topics": [
        "Productivity",
        "Website Builder",
        "No-Code"
      ],
      "total_upvote_count": 423,
      "comment_discussions_count": 101,
      "product_url": "https://www.producthunt.com/products/own-page",
      "thumbnail_url": "https://ph-files.imgix.net/395d97e7-f223-4e6c-97f6-74311ef41334.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 2,
      "product_name": "PixVerse V7",
      "tagline": "A flagship AI video model for fast, precise production",
      "topics": [
        "Developer Tools",
        "Artificial Intelligence",
        "Games"
      ],
      "total_upvote_count": 378,
      "comment_discussions_count": 58,
      "product_url": "https://www.producthunt.com/products/pixverse",
      "thumbnail_url": "https://ph-files.imgix.net/d366b0c0-55ef-4cad-9934-1d0b058bf67b.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 3,
      "product_name": "DFIRST",
      "tagline": "One shared Claude Code agent for marketing teams",
      "topics": [
        "Design Tools",
        "Marketing",
        "Artificial Intelligence"
      ],
      "total_upvote_count": 291,
      "comment_discussions_count": 65,
      "product_url": "https://www.producthunt.com/products/dfirst",
      "thumbnail_url": "https://ph-files.imgix.net/7bc103c9-d4ca-4cec-9dfe-c8c2239ac368.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    }
  ],
  "week": [
    {
      "rank": 1,
      "product_name": "Buffy by Freebuff",
      "tagline": "Your 100% free, unlimited personal AI assistant",
      "topics": [
        "Productivity",
        "Artificial Intelligence",
        "Vibe coding"
      ],
      "total_upvote_count": 633,
      "comment_discussions_count": 0,
      "product_url": "https://www.producthunt.com/products/freebuff-2",
      "thumbnail_url": "https://ph-files.imgix.net/f199d2b9-6269-48dc-9a4a-e6fb931834db.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 2,
      "product_name": "Bond",
      "tagline": "The AI manager for your work",
      "topics": [
        "Email",
        "Productivity",
        "Artificial Intelligence"
      ],
      "total_upvote_count": 566,
      "comment_discussions_count": 44,
      "product_url": "https://www.producthunt.com/products/bond-12",
      "thumbnail_url": "https://ph-files.imgix.net/9549c2a7-a9ae-4f01-aca2-0d295601434b.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 3,
      "product_name": "Kilo Desktop",
      "tagline": "Run coding agents side by side in one window",
      "topics": [
        "Productivity",
        "Open Source",
        "Developer Tools"
      ],
      "total_upvote_count": 462,
      "comment_discussions_count": 95,
      "product_url": "https://www.producthunt.com/products/kilocode",
      "thumbnail_url": "https://ph-files.imgix.net/7466b864-4496-4946-bad4-02b59a64a39d.jpeg?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    }
  ],
  "month": [
    {
      "rank": 1,
      "product_name": "beacon.sh",
      "tagline": "Open-source self-improving memory for AI coding agents",
      "topics": [
        "Open Source",
        "Developer Tools",
        "GitHub"
      ],
      "total_upvote_count": 614,
      "comment_discussions_count": 163,
      "product_url": "https://www.producthunt.com/products/asymptotelabs",
      "thumbnail_url": "https://ph-files.imgix.net/6d868f52-320c-40d2-b20d-ce28773f8ff5.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 2,
      "product_name": "Alsona",
      "tagline": "AI agents that turn buying signals into booked sales calls",
      "topics": [
        "Sales",
        "SaaS",
        "Artificial Intelligence"
      ],
      "total_upvote_count": 588,
      "comment_discussions_count": 225,
      "product_url": "https://www.producthunt.com/products/alsona",
      "thumbnail_url": "https://ph-files.imgix.net/c50aa249-8163-486f-84a1-9aaa96b4ec95.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 3,
      "product_name": "Wanaka Studio",
      "tagline": "Make and publish 3D games with the first AI game engine",
      "topics": [
        "Artificial Intelligence",
        "Games",
        "No-Code"
      ],
      "total_upvote_count": 509,
      "comment_discussions_count": 117,
      "product_url": "https://www.producthunt.com/products/wanaka-studio",
      "thumbnail_url": "https://ph-files.imgix.net/e046f162-a71f-463b-a770-e756983a9403.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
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
