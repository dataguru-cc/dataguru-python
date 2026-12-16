# Twitch Channel Profile API: Python example

Scrape Twitch streamer channel info, follower count, bio, social links, and broadcaster status.

A working Python example for the DataGuru **Twitch Channel Profile API**, a Twitch scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/twitch-profile/
- Documentation: https://dataguru.cc/documentation/twitch-profile/
- Endpoint: `POST https://api.dataguru.cc/api/v1/twitch/profile`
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
| `username` | string | yes | Twitch channel username or URL, e.g. ninja |

## Response

Top-level fields: `id`, `username`, `name`, `profile_url`, `profile_photo`, `banner`, `bio`, `followers`, `following`, `is_partner`, `is_affiliate`, `is_live`, `stream`, `last_broadcast`, `last_broadcast_url`, `color_hex`, `counts`, `external_links`, `social_links`, `panels`, `videos`, `clips`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "641972806",
  "username": "kaicenat",
  "name": "KaiCenat",
  "profile_url": "https://www.twitch.tv/kaicenat",
  "profile_photo": "https://static-cdn.jtvnw.net/jtv_user_pictures/bf6a04cf-3f44-4986-8eed-5c36bfad542b-profile_image-300x300.png",
  "banner": "https://static-cdn.jtvnw.net/jtv_user_pictures/dc54e6bc-e0ae-44ea-8f58-d97744344d96-profile_banner-480.png",
  "bio": "KaiCenat streams live on Twitch! Check out their videos, sign up to chat, and join their community.",
  "followers": 22259261,
  "following": null,
  "is_partner": true,
  "is_affiliate": false,
  "is_live": false,
  "stream": null,
  "last_broadcast": {
    "id": "321870914400",
    "title": "MEETING THE AVENGERS ON STREAM",
    "game": "Just Chatting",
    "started_at": "2026-12-12T19:25:53.572525Z",
    "url": "https://www.twitch.tv/videos/2956741889",
    "is_mature": false
  },
  "last_broadcast_url": "https://www.twitch.tv/videos/2956741889",
  "color_hex": "FA2929",
  "counts": {
    "followers": 22259261,
    "following": null,
    "videos_posted": 214,
    "clips_posted": 20
  },
  "external_links": [
    "https://www.instagram.com/kaicenat/?hl=en",
    "https://twitter.com/KaiCenat",
    "https://www.youtube.com/c/KaiCenat",
    "https://youtube.com/@kaicenatlive?si=auACMqFfcaTcLJXl",
    "https://www.twitch.tv/products/imkaicenat"
  ],
  "social_links": [],
  "panels": [
    {
      "id": "96051642",
      "title": "SUBSCRIBE",
      "description": "Subcribe Now!",
      "link_url": "https://www.twitch.tv/products/imkaicenat",
      "image_url": "https://panels.twitch.tv/panel-641972806-image-1a190c54-35c4-4483-823b-2de32c95ac7f"
    },
    {
      "id": "95957523",
      "title": "TWITTER",
      "description": "Go Follow My Twitter!",
      "link_url": "https://twitter.com/KaiCenat",
      "image_url": "https://panels.twitch.tv/panel-641972806-image-0be15b03-3cba-4664-9dbb-5aecc9fcbe7a"
    },
    {
      "id": "95957200",
      "title": "INSTAGRAM",
      "description": "Go Follow Me On IG!",
      "link_url": "https://www.instagram.com/kaicenat/",
      "image_url": "https://panels.twitch.tv/panel-641972806-image-908b9e33-b6d5-4298-8e8c-9358317a0b06"
    }
  ],
  "videos": [
    {
      "id": "2956741889",
      "title": "MEETING THE AVENGERS ON STREAM",
      "url": "https://www.twitch.tv/videos/2956741889",
      "views": 2961464,
      "duration": 9871,
      "published_at": "2026-12-12T16:41:18Z",
      "thumbnail": "https://static-cdn.jtvnw.net/cf_vods/d2vi6trrdongqn/50c844e3b26585a77558_kaicenat_321870914400_1797093673//thumb/thumb0-320x180.jpg"
    },
    {
      "id": "2956017265",
      "title": "🍿 WATCHING EVERY MARVEL MOVIE ON STREAM NEXT: The Fantastic Four: First Steps (2025) 🍿",
      "url": "https://www.twitch.tv/videos/2956017265",
      "views": 3138134,
      "duration": 66819,
      "published_at": "2026-12-11T22:07:21Z",
      "thumbnail": "https://static-cdn.jtvnw.net/cf_vods/d2vi6trrdongqn/8979096eda7f7282eee1_kaicenat_321858428384_1797026836//thumb/thumb0-320x180.jpg"
    },
    {
      "id": "2955651728",
      "title": "🍿 WATCHING EVERY MARVEL MOVIE ON STREAM NEXT: Black Panther: Wakanda Forever (2022) 🍿",
      "url": "https://www.twitch.tv/videos/2955651728",
      "views": 2163805,
      "duration": 25870,
      "published_at": "2026-12-11T14:55:55Z",
      "thumbnail": "https://static-cdn.jtvnw.net/cf_vods/d2vi6trrdongqn/0aa801a7575d8ce790ca_kaicenat_321853908448_1797000950//thumb/thumb0-320x180.jpg"
    }
  ],
  "clips": [
    {
      "id": "3608873821",
      "title": "Kevin Hart gets drenched",
      "url": "https://www.twitch.tv/kaicenat/clip/FaintCrazyEyeballMcaT-NQXM-eo18gDGQSDh",
      "views": 2732936,
      "duration": 17,
      "created_at": "2024-06-11T10:50:17Z",
      "game": "Just Chatting",
      "thumbnail": "https://static-cdn.jtvnw.net/twitch-video-assets/twitch-vap-video-assets-prod-us-west-2/be6a850b-571d-4f5b-9875-8ffaa54dc22e/landscape/thumb/thumb-0000000000-1920x1080.jpg"
    },
    {
      "id": "574125272",
      "title": "TRAVIS SCOTT WANTS TO DO A 24 HOUR STREAM",
      "url": "https://www.twitch.tv/kaicenat/clip/InnocentAntediluvianCarabeefPanicBasket-6MfF_-tWB7yv0_CD",
      "views": 1478964,
      "duration": 29,
      "created_at": "2024-06-23T13:37:39Z",
      "game": "ELDEN RING",
      "thumbnail": "https://static-cdn.jtvnw.net/twitch-video-assets/twitch-vap-video-assets-prod-us-west-2/ad5b6cd7-b103-42dc-8de2-cc2364d839d8/landscape/thumb/thumb-0000000000-1920x1080.jpg"
    },
    {
      "id": "2904639113",
      "title": "TYLA FRIENDONE KAI",
      "url": "https://www.twitch.tv/kaicenat/clip/PeppyBelovedWrenchPMSTwin-d9QSnX_sIrzsJ_YQ",
      "views": 1456857,
      "duration": 58,
      "created_at": "2024-03-25T04:19:37Z",
      "game": "Just Chatting",
      "thumbnail": "https://static-cdn.jtvnw.net/twitch-video-assets/twitch-vap-video-assets-prod-us-west-2/5725ec94-abef-4301-87bb-c776a4366ccb/landscape/thumb/thumb-0000000000-1920x1080.jpg"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Twitch Channel Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/twitch/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "ninja"}'
```

## Related APIs

- [Instagram Profile](../../social-media/instagram-profile/) (https://dataguru.cc/apis/instagram-profile/)
- [Instagram Post](../../social-media/instagram-post/) (https://dataguru.cc/apis/instagram-post/)
- [Instagram Comments](../../social-media/instagram-comments/) (https://dataguru.cc/apis/instagram-comments/)
- [TikTok Profile](../../social-media/tiktok-profile/) (https://dataguru.cc/apis/tiktok-profile/)
- [TikTok Post](../../social-media/tiktok-post/) (https://dataguru.cc/apis/tiktok-post/)
- [Reddit Post](../../social-media/reddit-post/) (https://dataguru.cc/apis/reddit-post/)
