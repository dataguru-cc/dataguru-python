# Twitch Game Category API: Python example

Scrape active streams, viewers, and channels for a Twitch game or category.

A working Python example for the DataGuru **Twitch Game Category API**, a Twitch scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/twitch-category/
- Documentation: https://dataguru.cc/documentation/twitch-category/
- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/category`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `category_slug` | string | yes | Game or category name/slug, e.g. counter-strike, just-chatting |

## Response

Top-level fields: `category`, `scraped_at`, `live_streams_count`, `total_viewers`, `streams`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "category": {
    "id": "32399",
    "name": "Counter-Strike",
    "slug": "counter-strike",
    "url": "https://www.twitch.tv/directory/category/counter-strike",
    "box_art": "https://static-cdn.jtvnw.net/ttv-boxart/32399-285x380.jpg",
    "description": "Counter-Strike has been the pioneering tactical shooter since the franchise debuted in November 2000. This legacy continues with CS2.\n"
  },
  "scraped_at": "2026-12-15T13:12:13.029224+00:00",
  "live_streams_count": 43,
  "total_viewers": 33158,
  "streams": [
    {
      "rank": 11,
      "stream_id": "317485171926",
      "title": "FACEIT PLACEMENT MATCHES DONE | GOING FOR RANK 1!!",
      "username": "f0rest",
      "broadcaster_name": "f0rest",
      "viewers": 878,
      "started_at": "2026-12-15T09:10:10Z",
      "language": "SV",
      "tags": [
        "Ranked",
        "Pro",
        "Beard",
        "Boomer",
        "Genius"
      ],
      "stream_url": "https://www.twitch.tv/f0rest",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_f0rest-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/d2e480bb-5c99-48ea-b6e2-5398042afcdc-profile_image-150x150.png"
    },
    {
      "rank": 18,
      "stream_id": "319777018742",
      "title": "🟢BRASIL NO TOPO NOVAMENTE🟢 ❗ g4❗nesha❗upgrader",
      "username": "y4s_",
      "broadcaster_name": "y4s_",
      "viewers": 591,
      "started_at": "2026-12-15T12:31:36Z",
      "language": "PT",
      "tags": [
        "Português",
        "y4s",
        "GamersClub",
        "csgo",
        "lobby"
      ],
      "stream_url": "https://www.twitch.tv/y4s_",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_y4s_-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/226fdf05-f090-46f9-9e54-85f60d094977-profile_image-150x150.png"
    },
    {
      "rank": 21,
      "stream_id": "317485909974",
      "title": "🟠 Возвращаем прайм 🟠new season 3500elo FACEIT🟠📍Delay 50sec 📍 !tg",
      "username": "frinncs",
      "broadcaster_name": "frinnCS",
      "viewers": 500,
      "started_at": "2026-12-15T11:36:36Z",
      "language": "RU",
      "tags": [
        "Русский",
        "English",
        "CS2",
        "faceit",
        "Esports"
      ],
      "stream_url": "https://www.twitch.tv/frinncs",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_frinncs-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/eca3914d-c677-49a8-9f05-0e79a6bedfb1-profile_image-150x150.png"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Twitch Game Category",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/twitch/category" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_slug": "counter-strike"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
