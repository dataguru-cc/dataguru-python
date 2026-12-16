# Kick Stream Details API: Python example

Scrape live stream status, current viewer count, stream title, category, and playback details on Kick.

A working Python example for the DataGuru **Kick Stream Details API**, a Kick scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kick-stream/
- Documentation: https://dataguru.cc/documentation/kick-stream/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kick/stream`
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
| `username` | string | no | Kick channel username or omit to browse top active streams |

## Response

Top-level fields: `is_live`, `username`, `name`, `message`, `stream`, `broadcaster`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "live_streams_tracked": 24,
  "total_viewers_tracked": 283586,
  "streams": [
    {
      "rank": 1,
      "stream_id": "01a279ca-3628-7e60-9a2c-ad6bc1455c51",
      "username": "korekore_ch",
      "name": "korekore_ch",
      "title": "【コレコレ】KICK闇ニュース！相談やSNSトラブル解決【ミラー、録画禁止】",
      "game": "Just Chatting",
      "game_slug": "just-chatting",
      "viewers": 41524,
      "started_at": "2026-12-15T13:00:25Z",
      "language": "ja",
      "tags": [],
      "stream_url": "https://kick.com/korekore_ch",
      "thumbnail": "https://web.kick.com/api/v1/channels/57035257/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/58166499/profile_image/conversion/e0edc160-d87e-40aa-b0e6-555b08583d3e-medium.webp"
    },
    {
      "rank": 2,
      "stream_id": "01a279ab-d4d0-7212-b095-be2412057fa4",
      "username": "absi",
      "name": "Absi",
      "title": "الى عجلون 🔥",
      "game": "IRL",
      "game_slug": "irl",
      "viewers": 27055,
      "started_at": "2026-12-15T12:27:14Z",
      "language": "ar",
      "tags": [],
      "stream_url": "https://kick.com/absi",
      "thumbnail": "https://web.kick.com/api/v1/channels/26869410/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/27894320/profile_image/conversion/9220a82c-b079-4970-ab0e-9818108e2a5f-medium.webp"
    },
    {
      "rank": 3,
      "stream_id": "01a2736c-34e8-7bb7-9068-f0dbc062f354",
      "username": "maherco",
      "name": "Maherco",
      "title": "مكملين معكم لنهاية السنة | سابثون🔥",
      "game": "EA Sports FC 27",
      "game_slug": "ea-sports-fc-27",
      "viewers": 22769,
      "started_at": "2026-12-14T07:20:01Z",
      "language": "ar",
      "tags": [],
      "stream_url": "https://kick.com/maherco",
      "thumbnail": "https://web.kick.com/api/v1/channels/11853347/thumbnail.jpeg?height=720",
      "profile_photo": "https://files.kick.com/images/user/12616473/profile_image/conversion/57bd5508-12ed-4108-a2b4-337833ed1c8c-medium.webp"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kick Stream Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kick/stream" \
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
