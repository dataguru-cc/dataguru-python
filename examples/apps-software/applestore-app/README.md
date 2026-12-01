# Apple App Store App Details API: Python example

Scrape Apple App Store app metadata, pricing, in-app purchases, ratings, version history, screenshots, video previews, privacy nutrition labels, reviews, and related apps.

A working Python example for the DataGuru **Apple App Store App Details API**, a Apple App Store scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/applestore-app/
- Documentation: https://dataguru.cc/documentation/applestore-app/
- Endpoint: `POST https://api.dataguru.cc/api/v1/applestore/app`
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
| `country` | string | no | Two-letter App Store country code (e.g. us, gb, de) Default: `us`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Apple App Store app ID (e.g. 1232780281 or id1232780281) or full app URL |

## Response

Top-level fields: `app_data`, `metrics_and_releases`, `media_and_privacy`, `reviews`, `related_apps`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "app_data": {
    "app_store_id": "1234567890",
    "app_bundle_id": "1234567890",
    "app_title": "string",
    "subtitle": "string",
    "app_url": "https://example.com/...",
    "description": "string",
    "developer_name": "string",
    "developer_url": "https://example.com/...",
    "developer_website": "string",
    "developer_email": "user@example.com",
    "seller": "string",
    "category_genre": "string",
    "genres": [
      "string"
    ],
    "keywords": [
      "string"
    ],
    "content_age_rating": "string",
    "price": {
      "model": "string",
      "paid_price": 0.0,
      "currency": "USD"
    },
    "in_app_purchases": [
      {
        "name": "string",
        "price": "string"
      }
    ],
    "languages": [
      "string"
    ],
    "compatibility": [
      "string"
    ],
    "copyright": "string",
    "is_editors_choice": false
  },
  "metrics_and_releases": {
    "star_rating": 0.0,
    "total_rating_count": 0,
    "rating_breakdown": {},
    "chart_position": "string",
    "download_bracket": "string",
    "current_version_number": "string",
    "release_date": "2026-01-01T12:00:00Z",
    "last_updated_date": "2026-01-01T12:00:00Z",
    "whats_new_release_notes": "string",
    "download_size_mb": 0.0,
    "version_history": [
      {
        "version": "string",
        "date": "2026-01-01T12:00:00Z",
        "notes": "string"
      }
    ]
  },
  "media_and_privacy": {
    "app_icon_url": "https://example.com/...",
    "preview_screenshots": {
      "phone": [
        "string"
      ],
      "tablet": [
        "string"
      ]
    },
    "video_promo_link": "https://example.com/...",
    "video_previews": [
      {
        "video_url": "https://example.com/...",
        "poster_url": "https://example.com/..."
      }
    ],
    "privacy_policy_url": "https://example.com/...",
    "app_privacy_nutrition_labels": {
      "data_used_to_track_you": [
        "string"
      ],
      "data_linked_to_you": [
        "string"
      ],
      "data_not_linked_to_you": [
        "string"
      ]
    },
    "accessibility": "string"
  },
  "reviews": {
    "editors_choice_notes": "string",
    "user_reviews": [
      {
        "id": "1234567890",
        "title": "string",
        "rating": 0,
        "author": "string",
        "date": "2026-01-01T12:00:00Z",
        "contents": "string"
      }
    ]
  },
  "related_apps": {
    "more_by_developer": [
      {}
    ],
    "similar_apps": [
      {}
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
