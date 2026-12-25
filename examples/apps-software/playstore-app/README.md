# Google Play Store App Details API: Python example

Scrape Google Play Store app metadata, developer contact info, pricing, installs, ratings, release notes, screenshots, promo video, Data Safety privacy labels, permissions, reviews, and related apps.

A working Python example for the DataGuru **Google Play Store App Details API**, a Google Play scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/playstore-app/
- Documentation: https://dataguru.cc/documentation/playstore-app/
- Endpoint: `POST https://api.dataguru.cc/api/v1/playstore/app`
- Price: $0.0021 per successful request ($2.10 per 1,000). New accounts get $1.00 of free credit.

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
| `country` | string | no | Two-letter Google Play country code (e.g. US, GB, DE) Default: `US`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `language` | string | no | Language code (e.g. en, es, fr) Default: `en`. |
| `target` | string | yes | Google Play package ID (e.g. notion.id, com.mojang.minecraftpe) or full Google Play app details URL |

## Response

Top-level fields: `app_data`, `metrics_and_releases`, `media_and_privacy`, `about_this_app`, `data_safety`, `app_support`, `reviews`, `more_by_developer`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "app_data": {
    "app_bundle_id": "com.spotify.music",
    "app_title": "Spotify: Music and Podcasts",
    "subtitle": "Listen to songs, play podcasts, create playlists and discover music you'll love",
    "app_url": "https://play.google.com/store/apps/details?id=com.spotify.music&hl=en",
    "description": "With the Spotify music and podcast app, you can play millions of songs, albums and original podcasts for free. We have even added audiobooks, so you can enjoy thousands of stories wherever you are! Stream music and podcasts, listen to audiobooks, discover albums, playlists or even single songs for free on your mobile or tablet. Subscribe to Spotify Premium to download and listen offline wherever…",
    "developer_name": "Spotify AB",
    "developer_id": "6523013212965523194",
    "developer_url": "https://play.google.com/store/apps/developer?id=Spotify+AB",
    "developer_website": "https://www.spotify.com",
    "developer_email": "name@example.com",
    "developer_address": "Regeringsgatan 19 111 53 Stockholm Sweden",
    "developer_phone": "+1 555-0100",
    "category_genre": "Music & Audio",
    "genres": [
      "Music & Audio"
    ],
    "content_age_rating": "Teen",
    "content_rating_details": [
      "Diverse Content: Discretion Advised",
      "In-App Purchases"
    ],
    "price": {
      "model": "Free with in-app purchases",
      "paid_price": 0.0,
      "currency": "USD"
    },
    "in_app_purchase_range": "$4.99 - $203.88 per item",
    "contains_ads": true,
    "required_android_version": ""
  },
  "metrics_and_releases": {
    "star_rating": 4.35,
    "total_rating_count": 36774607,
    "total_review_count": 1860512,
    "rating_breakdown": {
      "5_star": 27520578,
      "4_star": 3113903,
      "3_star": 1318820,
      "2_star": 1074411,
      "1_star": 3746873
    },
    "download_bracket": "1B+ downloads",
    "min_installs": 1000000000,
    "real_installs": 3232404364,
    "current_version_number": "",
    "release_date": "2014-05-27",
    "last_updated_date": "2026-12-14",
    "whats_new_release_notes": "We’re always making changes and improvements to Spotify. To make sure you don’t miss a thing, just keep your Updates turned on.",
    "download_size_mb": 0.0
  },
  "media_and_privacy": {
    "app_icon_url": "https://play-lh.googleusercontent.com/IzQgYCcnCFCD08GR-3bdtcT8xzOvrNkC84avGT5CwTX2VIqmTmKKJcP_Cd4JoBOdmCMlTndlOzV6hrthg2fOWA",
    "header_image_url": "https://play-lh.googleusercontent.com/WdedaGD6EAXZgy88wZM97aIcenQ5Cqzu_IUWBMMalkZmVe2lhv_3YqIUh-6pFqLv27kZ44cQX3qxyZTXHH-S91Q",
    "preview_screenshots": {
      "phone": [
        "https://play-lh.googleusercontent.com/pcsb/AEecphaG_hASwROQamE7HVGdV3koGB3Fj9uu0RoCh--yL--PuNmQLmrsWEuyoUJ8WQcGURjn1aocol2xx0xOmRwf0T0tpERKxHw",
        "https://play-lh.googleusercontent.com/pcsb/AEecphZOkv7M35ePOqpqO-GFASA38pNWnlbbf1eMJbaWhxIgsurq4KuYulDLygek7xnSqGDwH8nbqJJ2_5IUyOMmG0ONhadMwIqY",
        "https://play-lh.googleusercontent.com/pcsb/AEecpha6QHsR4fGHR_dv6w6sAiEioBNkujykGF66tBLQjiFVSbW0C8PDekbxrMM7Oh0O9LH2hXCGthRLESzX2AbSod60Aa6j_g",
        "https://play-lh.googleusercontent.com/pcsb/AEecphbBif3EWEPsnv59Xt_9QGgMxgtIPP2vgK7H4ptNYGeeXiWDVN_GrAixhdqIdzu3VFZAIDSMR_uUm8V_NhRAorHctIrLpY0",
        "https://play-lh.googleusercontent.com/pcsb/AEecphZel-S7zCOxnIWvf3YaBiPz7GhL82puBe3rspjsGqMkpmLc3RDT54BPYNk0mD_80OJ27o5OgxM7zxDS-texLsF_f0aVhMo"
      ],
      "tablet": [
        "https://play-lh.googleusercontent.com/woHezfX1sXXqfmd6wopeoBM-PfDHDxHL9qBmOsNAR1XcqHI1EykpX7KjJE1tRjx7HCBqKHvmcngqtpRodZZFkw",
        "https://play-lh.googleusercontent.com/WJrK-Iorpkb7z9PyGRAvd3f0pDIgcawFZLdPrNBqWq3e9baO18btGYGWdcVe2zvSW6uhuvxTra3AXaCntFf4gVc",
        "https://play-lh.googleusercontent.com/xCHklLau6-IDJyGtCPuEudcmZV3E1ICvoxk4tDeStIEIS1ESH3IlwbMlbqTU5C8IdPbtlKv-fvB5Pdq_psfI",
        "https://play-lh.googleusercontent.com/IotA2RUJRvflMv0OiWuAIuRO0k-iXTLMEX2pHoCqDyKYTNmXmG0fTZfdVXTvmguRbBbfR3nquAs-ksRFzL7Drvk",
        "https://play-lh.googleusercontent.com/0t8oRKkR56JkNrYT38R25pZSy1ybphAYwUpSlq1q6oIDglOt9yU6_NGoOQxx3x5Q2DQ3Bo46G-6Ra7PEYRrC"
      ]
    },
    "video_promo_link": "",
    "privacy_policy_url": "https://www.spotify.com/legal/privacy-policy/",
    "app_privacy_nutrition_labels": {
      "data_used_to_track_you": [
        "Personal info and Device or other IDs"
      ],
      "data_linked_to_you": [
        "Location",
        "Personal info"
      ],
      "security_practices": [
        "Data is encrypted in transit",
        "You can request that data be deleted"
      ]
    },
    "permissions": [
      "Identity",
      "Contacts",
      "Location",
      "Phone",
      "Photos/Media/Files"
    ]
  },
  "about_this_app": {
    "description": "With the Spotify music and podcast app, you can play millions of songs, albums and original podcasts for free. We have even added audiobooks, so you can enjoy thousands of stories wherever you are! Stream music and podcasts, listen to audiobooks, discover albums, playlists or even single songs for free on your mobile or tablet. Subscribe to Spotify Premium to download and listen offline wherever…",
    "short_description": "Listen to songs, play podcasts, create playlists and discover music you'll love",
    "updated_on": "2026-12-14",
    "tags": [
      "#1 top free music & audio",
      "Music & Audio"
    ]
  },
  "data_safety": {
    "overview": "Safety starts with understanding how developers collect and share your data. Data privacy and security practices may vary based on your use, region, and age. The developer provided this information and may update it over time.",
    "details_url": "https://play.google.com/store/apps/datasafety?id=com.spotify.music",
    "data_shared": [
      "Personal info and Device or other IDs"
    ],
    "data_collected": [
      "Location",
      "Personal info"
    ],
    "security_practices": [
      "Data is encrypted in transit",
      "You can request that data be deleted"
    ],
    "summary_items": [
      {
        "title": "This app may share these data types with third parties",
        "detail": "Personal info and Device or other IDs"
      },
      {
        "title": "This app may collect these data types",
        "detail": "Location, Personal info and 7 others"
      }
    ]
  },
  "app_support": {
    "website": "https://www.spotify.com",
    "support_email": "name@example.com",
    "privacy_policy_url": "https://www.spotify.com/legal/privacy-policy/",
    "about_developer": {
      "name": "Spotify AB",
      "email": "name@example.com",
      "address": "Regeringsgatan 19 111 53 Stockholm Sweden",
      "phone": "+1 555-0100"
    }
  },
  "reviews": {
    "user_reviews": [
      {
        "id": "f115d486-be74-4b29-8b3f-29030bc91d60",
        "author": "Bryan Christopher",
        "rating": 2,
        "date": "2026-09-03",
        "contents": "This will be the first time in 12 yrs that I have been dissatisfied with Spotify. For about 2 months, now, Spotify has been glitching. I subscribe to premium and for a while I have to endure the music stopping between each song, often forcing me to push play or select next track. I am also unable to add songs to my playlists. The last 2 months of fiddling with my phone trying desperately to get…",
        "thumbs_up": 251,
        "app_version": "9.1.78.2218",
        "developer_reply": "Hi, we hear you. We'd recommend following the troubleshooting steps on \"Spotify pauses / music stops\" at community.spotify.com. Updating the app to the latest version might also help with not being able to add songs. If nothing works, just reach out to our Customer Service by searching “Contact Us” at support.spotify.com."
      },
      {
        "id": "b78709c5-0c66-494e-b851-fab198bcdb2c",
        "author": "Cole Hall",
        "rating": 1,
        "date": "2026-09-16",
        "contents": "as of September 2026, this app is extremely difficult to use and will not play any of my playlists through without restarting or repeating multiple times certain songs. my algorithm is getting screwed because spotify is playing songs it thinks I need to listen too many times and not playing the music I actually enjoy listening too. Although I seem to be having a lot of issues with mobile…",
        "thumbs_up": 446,
        "app_version": "9.1.78.2218",
        "developer_reply": "Hey there! Thanks for letting us know about this issue. Have you tried a quick reinstall? If the same issue persists, we'd recommend reaching out to our Customer Service at support.spotify.com. Just search “Contact Us”."
      }
    ]
  },
  "more_by_developer": [
    {
      "app_bundle_id": "com.spotify.tv.android",
      "app_title": "Spotify: Music & Podcasts",
      "developer_name": "Spotify AB",
      "star_rating": 3.9,
      "app_url": "https://play.google.com/store/apps/details?id=com.spotify.tv.android",
      "app_icon_url": "https://play-lh.googleusercontent.com/7ghCqs4kKYrQpTECddnejlSeAXgpdiiKlIghuDR869MpF5msXdPsd3gqjC6lstD_NfJkmP0LAUJTty7UACcrLw"
    },
    {
      "app_bundle_id": "fm.anchor.android",
      "app_title": "Spotify for Creators",
      "developer_name": "Spotify AB",
      "star_rating": 3.7,
      "app_url": "https://play.google.com/store/apps/details?id=fm.anchor.android",
      "app_icon_url": "https://play-lh.googleusercontent.com/LsJlnsamYWU2b65Jv47LjqbzJgfLTui6WZr35WT8-iiUY_ujGEz-CrE-YdmT6O6WiREKvAP3W4QdMxAAICkv3DM"
    },
    {
      "app_bundle_id": "com.spotify.s4a",
      "app_title": "Spotify for Artists",
      "developer_name": "Spotify AB",
      "star_rating": 3.6,
      "app_url": "https://play.google.com/store/apps/details?id=com.spotify.s4a",
      "app_icon_url": "https://play-lh.googleusercontent.com/wCwpVbMQLgoGMLyH8ouQUdWsq9W6-kpDPnwM-RteYiNQScIKE9h_Dzza8vCwMlQEzGkt90NqlkK_tygXlwWrwQ"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Play Store App Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/playstore/app" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "notion.id"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
