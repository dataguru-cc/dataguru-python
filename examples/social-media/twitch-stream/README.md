# Twitch Live Stream API: Python example

Scrape live stream status, stream title, game/category, viewer count, and uptime on Twitch.

A working Python example for the DataGuru **Twitch Live Stream API**, a Twitch scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/twitch-stream/
- Documentation: https://dataguru.cc/documentation/twitch-stream/
- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/stream`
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
| `username` | string | no | Twitch username or omit to browse top active streams |

## Response

Top-level fields: `is_live`, `username`, `name`, `message`, `stream`, `last_broadcast`, `broadcaster`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "live_streams_tracked": 28,
  "total_viewers_tracked": 343382,
  "streams": [
    {
      "rank": 11,
      "username": "kamet0",
      "name": "Kamet0",
      "title": "DERNIER JOUR, TOUT SE JOUE MAINTENANT | RUSH MASTER SUR LOL EN DUO AVEC DOMINGO ! JOUR 5/5 (!dpm)",
      "game": "League of Legends",
      "viewers": 10510,
      "started_at": "2026-12-15T06:36:30Z",
      "language": "FR",
      "tags": [
        "Français",
        "LEC",
        "leagueoflegends",
        "esport",
        "VCT"
      ],
      "stream_url": "https://www.twitch.tv/kamet0",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_kamet0-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/dbca03f2-578c-454f-8fa8-a76b089164e4-profile_image-150x150.png",
      "followers": 2147135
    },
    {
      "rank": 26,
      "username": "haumpah",
      "name": "하음파_",
      "title": "Revenge Time🔥 (12/15) 復仇之刃 .. ! 🗡️🗡️",
      "game": "Just Chatting",
      "viewers": 4340,
      "started_at": "2026-12-15T11:43:43Z",
      "language": "KO",
      "tags": [
        "한국어",
        "中文",
        "korean",
        "Dance",
        "kpop"
      ],
      "stream_url": "https://www.twitch.tv/haumpah",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_haumpah-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/27f8da21-5138-41b1-b6fb-536d4ef38058-profile_image-150x150.png",
      "followers": 106057
    },
    {
      "rank": 28,
      "username": "dmitry_lixxx",
      "name": "Dmitry_Lixxx",
      "title": "100 000 ЖИТЕЛЕЙ | !tg !winline !ЯО",
      "game": "Cities: Skylines II",
      "viewers": 4096,
      "started_at": "2026-12-15T08:55:13Z",
      "language": "RU",
      "tags": [
        "Русский",
        "ESL",
        "major",
        "CS2",
        "IRL"
      ],
      "stream_url": "https://www.twitch.tv/dmitry_lixxx",
      "thumbnail": "https://static-cdn.jtvnw.net/previews-ttv/live_user_dmitry_lixxx-640x360.jpg",
      "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/a0926e97-e614-431c-ae1d-57d668656ea5-profile_image-150x150.png",
      "followers": 2000095
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Twitch Live Stream",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/twitch/stream" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
