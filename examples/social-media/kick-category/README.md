# Kick Category Directory API: Python example

Scrape top live channels, viewer counts, and tags for a specific category on Kick.

A working Python example for the DataGuru **Kick Category Directory API**, a Kick scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kick-category/
- Documentation: https://dataguru.cc/documentation/kick-category/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/category`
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
| `category_slug` | string | yes | Category slug as in URL, e.g. grand-theft-auto-v, just-chatting |

## Response

Top-level fields: `category`, `scraped_at`, `live_streams_count`, `total_viewers`, `streams`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "category": {
    "id": "8",
    "name": "Grand Theft Auto V (GTA)",
    "slug": "grand-theft-auto-v",
    "url": "https://kick.com/category/grand-theft-auto-v",
    "banner": "https://files.kick.com/images/subcategories/8/banner/conversion/dfc3bcf9-6dd1-4f88-bdac-066f17b7d14d-banner.webp",
    "description": "Grand Theft Auto V is a vast open world game set in Los Santos, a sprawling sun-soaked metropolis struggling to stay afloat in an era of economic uncertainty and cheap reality TV. The game blends storytelling and gameplay in new ways as players repeatedly jump in and out of the lives of the game’s three lead characters, playing all sides of the game’s interwoven story.",
    "tags": [
      "Shooter",
      "Action",
      "Open World"
    ],
    "followers_count": 5143138
  },
  "scraped_at": "2026-12-15T13:09:07.335816+00:00",
  "live_streams_count": 24,
  "total_viewers": 84672,
  "streams": [
    {
      "rank": 1,
      "stream_id": "01a276de-9b70-7019-8f7e-69333a7172b4",
      "title": "خرطوم العريس لايف",
      "username": "3mr",
      "broadcaster_name": "3mr",
      "viewers": 19647,
      "started_at": "2026-12-14T23:23:50Z",
      "language": "ar",
      "tags": [],
      "stream_url": "https://kick.com/3mr",
      "thumbnail": "https://web.kick.com/api/v1/channels/29513073/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/30555929/profile_image/conversion/be0532d2-d280-44fa-b51f-156475152724-medium.webp"
    },
    {
      "rank": 2,
      "stream_id": "01a2795d-cc40-7da9-bc98-ebccfa796de5",
      "title": "เมืองลุกเป็นไฟ !!",
      "username": "lazenxd",
      "broadcaster_name": "LAZENXD",
      "viewers": 8761,
      "started_at": "2026-12-15T11:02:00Z",
      "language": "th",
      "tags": [],
      "stream_url": "https://kick.com/lazenxd",
      "thumbnail": "https://web.kick.com/api/v1/channels/119089770/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/120340753/profile_image/conversion/c1afbfb0-6dfe-4e4b-8de6-e3f48d5c4083-medium.webp"
    },
    {
      "rank": 3,
      "stream_id": "01a27900-6a00-79c2-992a-ee13453427de",
      "title": "!MT | IAA | ابو عكفة",
      "username": "majah92",
      "broadcaster_name": "Majah92",
      "viewers": 8126,
      "started_at": "2026-12-15T09:20:00Z",
      "language": "ar",
      "tags": [],
      "stream_url": "https://kick.com/majah92",
      "thumbnail": "https://web.kick.com/api/v1/channels/5811840/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/5904315/profile_image/conversion/0fcd35cb-5aa0-4577-b709-b971aa617083-medium.webp"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kick Category Directory",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kick/category" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_slug": "grand-theft-auto-v"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
