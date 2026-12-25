# Google Play Store Search API: Python example

Search the Google Play Store by keyword and scrape app results including package ID, title, developer, category, ratings, downloads, pricing, screenshots, and promo video.

A working Python example for the DataGuru **Google Play Store Search API**, a Google Play scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/playstore-search/
- Documentation: https://dataguru.cc/documentation/playstore-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/playstore/search`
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
| `country` | string | no | Two-letter Google Play country code (e.g. US, GB) Default: `US`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `language` | string | no | Language code (e.g. en, es) Default: `en`. |
| `query` | string | yes | Search query term (e.g. notion, minecraft) or full Google Play search URL |

## Response

Top-level fields: `search_query`, `country`, `language`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_query": "notion",
  "country": "US",
  "language": "en",
  "total_results": 38,
  "results": [
    {
      "position": 8,
      "app_bundle_id": "md.obsidian",
      "app_title": "Obsidian",
      "subtitle": "Obsidian is a powerful knowledge base that works on top of<br>a local folder of plain text Markdown files.<br><br>It is a second brain, for you, forever. Now available on the go for Android!<br><br>Features include:<br>- Customizable toolbar<br>- Pull down quick actions<br>- Graph view<br>- Share to and from Obsidian<br>- Community plugins<br>- Themes<br>- Sidebar pinning for tablet",
      "developer_name": "Dynalist Inc.",
      "category_genre": "Productivity",
      "app_url": "https://play.google.com/store/apps/details?id=md.obsidian",
      "app_icon_url": "https://play-lh.googleusercontent.com/EOc78hD6qrp266Xj7niPm_bCTBvDRLCo28VzlxvWHHGDaRPDC4kauewgaIgCurZhkqfglVjEex4Gk0QdLCnKWg",
      "star_rating": 4.5,
      "download_bracket": "5,000,000+ downloads",
      "content_age_rating": "Everyone",
      "price": {
        "model": "Free",
        "display_price": "Free",
        "paid_price": 0.0,
        "currency": "USD",
        "is_free": true,
        "has_in_app_purchases": false
      },
      "preview_screenshots": [
        "https://play-lh.googleusercontent.com/Clit1R4ds6j17elulTT2Ccy0UhRNTUQONDM-F8sFgHitZu0p9NGcpgA1TranKxto6ZDuFXlujdq2g8q6XXPe1LQ",
        "https://play-lh.googleusercontent.com/zBv0L2oSJ7kbHle8AhHlsWaGWO2Z3fQpVoVWnwYZHlsgJnAceFhADXFlguzYG775FRdWI9HymkNXrTYGyEU0Bg",
        "https://play-lh.googleusercontent.com/Y27-uuQXEI0Rmqy8OeR98OPFcsDOptmZcS2b4cgjFiZaf1sfhu8zE1Ff1Gku7MwYDv5aDtV-rzlBaDrLjtDG",
        "https://play-lh.googleusercontent.com/z_FCUTwNp_CQjXZzUSC9RFt0_fViaW6fJsfIS8RNCpG1iwowTLUnipTv-swRlPZvSISz_tm7zVD0JjChjUbo3w",
        "https://play-lh.googleusercontent.com/ZY3wyB4wON4ZkphslAXsTdZUCGGLanNhNL7KRzWhQh0fYye4s1Z6cHkBYlOEiF2Ie3ht4Oy4888EJ8qpFMrwjQ"
      ],
      "video_promo_link": ""
    },
    {
      "position": 10,
      "app_bundle_id": "com.google.android.calendar",
      "app_title": "Google Calendar",
      "subtitle": "Get the official Google Calendar app, for your Android phone, tablet, or Wear OS device to stay organized and plan your day. Make the most of your day with easy event creation, multiple calendars, customizable views, widgets, tasks, and more<br><br><br>With Google Calendar, you can: <br>• Get events automatically added to your Calendar from Gmail, including flight, hotel, concert, and restaurant…",
      "developer_name": "Google LLC",
      "category_genre": "Productivity",
      "app_url": "https://play.google.com/store/apps/details?id=com.google.android.calendar",
      "app_icon_url": "https://play-lh.googleusercontent.com/vEoqLbT_QkYcEaawWBRc22N6i98OUtOUpM1LmKdVs_xx7lCsUyFfV0ZiqoUXjMijUteiBhhN4K5MpoF96FRNOg",
      "star_rating": 4.6,
      "download_bracket": "10,000,000,000+ downloads",
      "content_age_rating": "Everyone",
      "price": {
        "model": "Free",
        "display_price": "Free",
        "paid_price": 0.0,
        "currency": "USD",
        "is_free": true,
        "has_in_app_purchases": false
      },
      "preview_screenshots": [
        "https://play-lh.googleusercontent.com/5sVZzBzch4nuyTKZoCAguLBMeUtmDEoLVw9D0SjUpLv1PTLxe6uzxvPrVz7ix6gPjiWwvdF1ljHi4SxmBfk9hw",
        "https://play-lh.googleusercontent.com/rA4cIrRVX55GU2hZOTV9AyUStDhS-TZkifhereADgF1sx416CrPoSOCVJicrHQu1gI39D_FuJ0nTezDiM4SiG7w",
        "https://play-lh.googleusercontent.com/nAad7MPK6QZYdidZsdUy_kYXh02kE_nguQeuSB7EtjNzkfAse2wKVj_J67DVTMYBOuWbSQoHCl8LeTaw9L5f",
        "https://play-lh.googleusercontent.com/z0KXKLr8DvZMaf-cokqCLAA2e3p3A24B8tpLMPUJppQ9JNit2LLXmxtdkH5hBCSz7QI8K2FHcMHI2CTYzMnOzQ",
        "https://play-lh.googleusercontent.com/lgXk86QTxH5QmaM4tsZ-AbpRIRZXlytWtiBsuv3gGOi6YFngi6Yq4q5uhJNt4AdUI8pYH_J0PNgJlPPzAdN0B80"
      ],
      "video_promo_link": ""
    },
    {
      "position": 25,
      "app_bundle_id": "study.thea.www.twa",
      "app_title": "Thea: Study Smart",
      "subtitle": "<b>Reduce Stress and Save Time with Thea—Your Smart Study Partner</b><br>Thea is your solution for smarter studying. Designed to save you time and reduce stress, Thea helps you focus on what matters most—mastering your material efficiently while leaving more time for the things you love.<br><br><b>Smarter Tools for Better Results</b><br>Thea offers a powerful set of features tailored to help…",
      "developer_name": "Thea Study",
      "category_genre": "Education",
      "app_url": "https://play.google.com/store/apps/details?id=study.thea.www.twa",
      "app_icon_url": "https://play-lh.googleusercontent.com/gpH8cA1p2a8qj36rVFa_Hkf_Tyu1hOYu65Ga8oOn8HH9D4tCwpdZqCiEeG3qF1BdRYimkI7c-oJijVbbVLB5",
      "star_rating": 4.7,
      "download_bracket": "1,000,000+ downloads",
      "content_age_rating": "Everyone 10+",
      "price": {
        "model": "Free",
        "display_price": "Free",
        "paid_price": 0.0,
        "currency": "USD",
        "is_free": true,
        "has_in_app_purchases": false
      },
      "preview_screenshots": [
        "https://play-lh.googleusercontent.com/qzj-ITnkPjZsO-xNBpFAv3npFgZug431D45eZ3sY5dV7XvuOOQRUuPcpWCQvYBejj6-9BYR7a_qFPg_SedmDnw",
        "https://play-lh.googleusercontent.com/j1LjZwRUQMa6QPSoyVAQkgjsKscHQz3ffj2-qavtanyoaZcsb79SWdrbgxksP1DYM9ClB-pk9wrx1aWI5Z1Q",
        "https://play-lh.googleusercontent.com/-Dm_2mYVfnAT44anZ3C6hZimwuNMgQ9xSoo3ba79SsPAUt7r1onBy0uq4wWPMglUXZJzVg05ROBY_a5LUWDGKEc",
        "https://play-lh.googleusercontent.com/IdvO4J8-dvhCY-NbzKSaob1U_eaLIBCdt178PqoH0B9VQq91458h2NHQJ4ylK11lVUjelWUSMXp7lGkVkdOQjOM",
        "https://play-lh.googleusercontent.com/Of8ZA_V1EYwVkw_S_z02hIVRB3_ZZdbvIggsXxool2W0jccFMFN6-t6lL3IBGTswQAFhn8b57Q--gbU87NNQNA"
      ],
      "video_promo_link": ""
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Play Store Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/playstore/search" \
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
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
