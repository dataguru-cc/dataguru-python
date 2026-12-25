# Apple App Store App Details API: Python example

Scrape Apple App Store app metadata, pricing, in-app purchases, ratings, version history, screenshots, video previews, privacy nutrition labels, reviews, and related apps.

A working Python example for the DataGuru **Apple App Store App Details API**, a Apple App Store scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/applestore-app/
- Documentation: https://dataguru.cc/documentation/applestore-app/
- Endpoint: `POST https://api.dataguru.cc/api/v1/applestore/app`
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
| `country` | string | no | Two-letter App Store country code (e.g. us, gb, de) Default: `us`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Apple App Store app ID (e.g. 1232780281 or id1232780281) or full app URL |

## Response

Top-level fields: `app_data`, `metrics_and_releases`, `media_and_privacy`, `reviews`, `related_apps`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "app_data": {
    "app_store_id": "389801252",
    "app_bundle_id": "com.burbn.instagram",
    "app_title": "Instagram",
    "subtitle": "Videos, creators & friends",
    "app_url": "https://apps.apple.com/us/app/instagram/id389801252",
    "description": "Little moments lead to big friendships. Share yours on Instagram. — From Meta Connect with friends, find other fans, and see what people around you are up to and into. Explore your interests and post what's going on, from your daily moments to life's highlights. Share what you’re up to and into: - Turn your life into a movie and discover short, entertaining videos on Instagram with Reels. - Keep…",
    "developer_name": "Instagram, Inc.",
    "developer_url": "https://apps.apple.com/us/developer/instagram-inc/id389801255",
    "developer_website": "http://instagram.com/",
    "developer_email": "",
    "seller": "Instagram, Inc.",
    "category_genre": "Photo & Video",
    "genres": [
      "Photo & Video",
      "Social Networking"
    ],
    "keywords": [
      "Photo & Video",
      "Social Networking",
      "Filters",
      "Friendship",
      "Social Media"
    ],
    "content_age_rating": "13+",
    "price": {
      "model": "Free with in-app purchases",
      "paid_price": 0.0,
      "currency": "USD"
    },
    "in_app_purchases": [
      {
        "name": "Instagram Badge",
        "price": "$4.99"
      },
      {
        "name": "Meta Verified Standard",
        "price": "$14.99"
      }
    ],
    "languages": [
      "English",
      "Bengali",
      "Croatian",
      "Czech",
      "Danish"
    ],
    "compatibility": [
      "iPhone Requires iOS 16.3 or later.",
      "iPad Requires iPadOS 16.3 or later.",
      "Apple TV Requires tvOS 26.0 or later."
    ],
    "copyright": "© 2018 Instagram, LLC.",
    "is_editors_choice": false
  },
  "metrics_and_releases": {
    "star_rating": 4.7,
    "total_rating_count": 29815872,
    "rating_breakdown": {
      "5_star": 25577679,
      "4_star": 2014841,
      "3_star": 701458,
      "2_star": 278259,
      "1_star": 1243635
    },
    "chart_position": "#3 in Photo & Video",
    "download_bracket": "",
    "current_version_number": "459.0.0",
    "release_date": "2026-07-20",
    "last_updated_date": "2026-12-14",
    "whats_new_release_notes": "Performance optimizations and stability improvements for a smoother, more reliable experience.",
    "download_size_mb": 738.5,
    "version_history": [
      {
        "version": "459.0.0",
        "date": "2026-12-14",
        "notes": "Performance optimizations and stability improvements for a smoother, more reliable experience."
      },
      {
        "version": "458.0.0",
        "date": "2026-12-07",
        "notes": "Performance optimizations and stability improvements for a smoother, more reliable experience."
      }
    ]
  },
  "media_and_privacy": {
    "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/88/4d/2c/884d2cda-c761-329c-3e84-81f427095b14/Prod-0-0-1x_U007epad-0-0-0-1-0-0-sRGB-85-220.png/1200x630wa.png",
    "preview_screenshots": {
      "phone": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/03/86/38/03863849-4a6c-5c2e-1b1f-40e5a113be39/1_iOS_6.5.jpg/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/29/e1/77/29e177b3-ca50-ff4c-66c9-5be00edb2021/2_iOS_6.5.jpg/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/37/94/e8/3794e8bd-2a05-0c9b-0055-468f7d0513ca/3_iOS_6.5.jpg/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/48/ef/14/48ef14e5-399f-9775-4791-68c1b7eaf401/4_iOS_6.5.jpg/1284x2778bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/4b/b5/c7/4bb5c757-b1a4-9772-5855-aebc74ddfee4/5_iOS_6.5.jpg/1284x2778bb.jpg"
      ],
      "tablet": [
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/2a/42/e5/2a42e57f-65c1-ef14-4a53-8f8c2282d2b5/13__Following_tab.png/2752x2064bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/27/59/4d/27594d0e-8208-ef54-ffbf-042f2319c394/13__Home.png/2752x2064bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/c1/45/3c/c1453c4c-11d4-8449-af9c-89859ace6eb2/13__Reels_comments.png/2752x2064bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/0d/90/62/0d906295-ba24-c297-7359-8e44916b2b0b/13__Stories.png/2752x2064bb.jpg",
        "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/5d/30/17/5d3017ae-5916-446b-8e80-37973ff397ae/13__Direct.png/2752x2064bb.jpg"
      ]
    },
    "video_promo_link": "https://apptrailers.itunes.apple.com/itunes-assets/PurpleVideo221/v4/ee/86/c6/ee86c647-bb08-37d2-2b6b-304c18642f27/P1466534171_default.m3u8",
    "video_previews": [
      {
        "video_url": "https://apptrailers.itunes.apple.com/itunes-assets/PurpleVideo221/v4/ee/86/c6/ee86c647-bb08-37d2-2b6b-304c18642f27/P1466534171_default.m3u8",
        "poster_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleVideo221/v4/ab/af/d1/abafd1b4-0c04-1f4c-b28f-90ac5576decd/OBJECT_PROXY938f66a8-bc69-4f91-bd1b-15ed5a45376e_KEY_FRAME_OUTPUT_5033_OBJECT_PROXY938f66a8-bc69-4f91-bd1b-15ed5a45376e.png/886x1920bb.jpg"
      }
    ],
    "privacy_policy_url": "http://instagram.com/legal/privacy/",
    "app_privacy_nutrition_labels": {
      "data_used_to_track_you": [
        "Contact Info",
        "Identifiers",
        "Other Data"
      ],
      "data_linked_to_you": [
        "Health & Fitness",
        "Purchases",
        "Financial Info",
        "Location",
        "Contact Info"
      ],
      "data_not_linked_to_you": []
    },
    "accessibility": "The developer has not yet indicated which accessibility features this app supports. Learn More"
  },
  "reviews": {
    "editors_choice_notes": "",
    "user_reviews": [
      {
        "id": "13539617732",
        "title": "Questionable security and no human being to talk to about it!",
        "rating": 5,
        "author": "JJLin283",
        "date": "2025-12-21",
        "contents": "I wouldn’t be writing this review, if I had been capable of talking to actual person! In the middle of the night, while I was asleep, someone succeeded at hacking into one of my Instagram accounts…after only two failed attempts! At the time of the first two attempts, which, again, happened while I was asleep, Instagram sent codes to my phone. On the third attempt, a message was sent to me via…"
      },
      {
        "id": "11443389782",
        "title": "Creative and User-Enhancing Suggestions",
        "rating": 5,
        "author": "wucls",
        "date": "2024-07-01",
        "contents": "Dear Instagram Developers, I hope this message finds you well. I am writing to offer a few suggestions that I believe would greatly benefit and enhance the functionality of Instagram. Firstly, I propose the inclusion of a feature that would allow users to add music to their profiles. This addition would undoubtedly add a whole new dimension of creativity and personalization, empowering users to…"
      }
    ]
  },
  "related_apps": {
    "more_by_developer": [
      {
        "app_store_id": "6446901002",
        "app_bundle_id": "com.burbn.barcelona",
        "app_title": "Threads",
        "subtitle": "Join the conversation",
        "star_rating": 4.6,
        "app_url": "https://apps.apple.com/us/app/threads/id6446901002",
        "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/4d/39/35/4d3935f5-93a9-4140-2fc6-b7538f1123cc/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg"
      },
      {
        "app_store_id": "6738967378",
        "app_bundle_id": "com.burbn.basel",
        "app_title": "Edits: Video Editor",
        "subtitle": "Video maker from Instagram",
        "star_rating": 4.8,
        "app_url": "https://apps.apple.com/us/app/edits-video-editor/id6738967378",
        "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/69/df/33/69df33c4-2ff6-4e9d-2dab-718383f7eaf8/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg"
      }
    ],
    "similar_apps": [
      {
        "app_store_id": "447188370",
        "app_bundle_id": "com.toyopagroup.picaboo",
        "app_title": "Snapchat",
        "subtitle": "Share the moment!",
        "star_rating": 4.5,
        "app_url": "https://apps.apple.com/us/app/snapchat/id447188370",
        "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/33/bd/a4/33bda426-c27e-3da0-b837-22e18c277b56/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg"
      },
      {
        "app_store_id": "544007664",
        "app_bundle_id": "com.google.ios.youtube",
        "app_title": "YouTube",
        "subtitle": "Videos, Music and Live Streams",
        "star_rating": 4.7,
        "app_url": "https://apps.apple.com/us/app/youtube/id544007664",
        "app_icon_url": "https://is1-ssl.mzstatic.com/image/thumb/PurpleSource221/v4/bc/92/e3/bc92e3a6-f0e1-2854-1e6e-e5970df40031/Placeholder.mill/1024x1024Icon.ApSiOS01.jpg"
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Apple App Store App Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/applestore/app" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "1232780281"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
