# Apple App Store Search API: Python example

Search the Apple App Store by keyword and scrape app results including bundle ID, title, developer, ratings, pricing, screenshots, and promo videos.

A working Python example for the DataGuru **Apple App Store Search API**, a Apple App Store scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/applestore-search/
- Documentation: https://dataguru.cc/documentation/applestore-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/applestore/search`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `country` | string | no | Two-letter App Store country code (e.g. us, gb) Default: `us`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `platform` | string | no | Target Apple platform (iphone, ipad, mac) Default: `iphone`. |
| `query` | string | yes | Search query term (e.g. notion, minecraft) or full Apple App Store search URL |

## Response

Top-level fields: `search_query`, `country`, `platform`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_query": "spotify",
  "country": "us",
  "platform": "iphone",
  "total_results": 11,
  "results": [
    {
      "position": 1,
      "app_store_id": "324684580",
      "app_bundle_id": "com.spotify.client",
      "app_title": "Spotify: Music and Podcasts",
      "subtitle": "Songs, Playlists & Audiobooks",
      "developer_name": "Spotify",
      "app_url": "https://apps.apple.com/us/app/spotify-music-and-podcasts/id324684580",
      "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/05/31/5a/05315af8-03be-c4fe-dc90-1b3378e81907/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg",
      "star_rating": 4.8,
      "rating_count": "44M",
      "content_age_rating": "13+",
      "is_editors_choice": false,
      "price": {
        "model": "Free",
        "display_price": "Free",
        "is_free": true,
        "has_in_app_purchases": false
      },
      "editorial_tagline": "",
      "preview_screenshots": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/52/e0/c5/52e0c588-54d4-7f85-d6a9-c6b7c29f6bea/IOS_-_6.5_-_S01_-_EN_-_US.png/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/13/eb/dd/13ebdd39-b35a-1fae-a451-efa0bf6883d0/IOS_-_6.5_-_S02_-_EN_-_US.png/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/92/d5/63/92d5632a-bf6a-1145-f35a-e3edd26198a6/IOS_-_6.5_-_S02_-__U005bEnglish__U0028US_U0029_U005d.png/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/7d/a3/bc/7da3bca2-71a1-359f-acaa-4e764f49462b/IOS_-_6.5_-_S03_-_EN_-_US.png/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/c2/84/8d/c2848dfa-cad1-3463-b41d-7d5b7d8bd26b/IOS_-_6.5_-_S04_-_EN_-_US.png/1284x2778bb.jpg"
      ],
      "video_promo_link": ""
    },
    {
      "position": 3,
      "app_store_id": "835599320",
      "app_bundle_id": "com.zhiliaoapp.musically",
      "app_title": "TikTok - Videos, Shop & LIVE",
      "subtitle": "Watch, discover and stream!",
      "developer_name": "TikTok Ltd.",
      "app_url": "https://apps.apple.com/us/app/tiktok-videos-shop-live/id835599320",
      "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/c3/78/29/c378291e-b4fb-631d-5e79-9c7eac4d4e5c/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg",
      "star_rating": 4.7,
      "rating_count": "18M",
      "content_age_rating": "13+",
      "is_editors_choice": true,
      "price": {
        "model": "Free with in-app purchases",
        "display_price": "Free",
        "is_free": true,
        "has_in_app_purchases": true
      },
      "editorial_tagline": "Share your best videos",
      "preview_screenshots": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/8e/62/46/8e624667-07ca-3077-1d10-d3280af7cf3d/oIBiEALDg7vSpAA8ksZLbCAgixZPCPIksi6Ay.png/1242x2688bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/4a/a2/c2/4aa2c2f1-2107-401f-2c0a-cb7e57007cb7/441e43e3-89b2-4c48-8ebc-c5df7d15a31d_STEM_iOS_2688.png/1242x2688bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/ed/a1/94/eda194cc-bf67-1649-7eb7-1335ed7ce31d/6eccded7-462a-4aa7-9487-3ec05960d1dd_Mother_iOS_2688.png/1242x2688bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/e5/2b/75/e52b75e9-3ad4-f63b-b5c1-5948ab9c5d9d/fddb1f6c-e83a-4842-8aae-a5b5682ee5e8_Recipe_iOS_2688.png/1242x2688bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/f8/87/0d/f8870d8c-da94-e9b4-4b7c-229ffca3653b/e5879dad-3711-4211-a3e3-d5ad1d35a8a8_Winter_AI_iOS_2688.png/1242x2688bb.jpg"
      ],
      "video_promo_link": "https://apptrailers.itunes.apple.com/itunes-assets/PurpleVideo221/v4/25/ec/23/25ec2357-6a75-3fe7-a01d-9ecfd4633c59/P1530270508_default.m3u8"
    },
    {
      "position": 10,
      "app_store_id": "284035177",
      "app_bundle_id": "com.pandora",
      "app_title": "Pandora: Music & Podcasts",
      "subtitle": "Discover New Songs & Artists",
      "developer_name": "Pandora Media, LLC",
      "app_url": "https://apps.apple.com/us/app/pandora-music-podcasts/id284035177",
      "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/d3/4f/50/d34f5087-5531-4b79-014d-093ad6220fbf/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg",
      "star_rating": 4.8,
      "rating_count": "11M",
      "content_age_rating": "13+",
      "is_editors_choice": false,
      "price": {
        "model": "Free with in-app purchases",
        "display_price": "Free",
        "is_free": true,
        "has_in_app_purchases": true
      },
      "editorial_tagline": "Now on HomePod",
      "preview_screenshots": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/a1/3a/aa/a13aaaf8-0139-7ead-3637-19d6320906d8/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_01.png/1320x2868bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/af/56/e6/af56e610-5b8b-121e-3ed0-310a6970e26f/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_02.png/1320x2868bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/1d/55/c7/1d55c790-0b67-cfa5-c29c-46376716ec68/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_03.png/1320x2868bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/44/07/be/4407be32-e3b0-125f-4684-fa766168042d/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_04.png/1320x2868bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/d9/fb/72/d9fb72e6-eb51-bb4a-51e6-754402f2ad86/Pandora_Media_Pandora_US_iOS_SS-Mockups_261123_05.png/1320x2868bb.jpg"
      ],
      "video_promo_link": ""
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Apple App Store Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/applestore/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "notion"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
