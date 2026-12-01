# Google Play Store App Details API: Python example

Scrape Google Play Store app metadata, developer contact info, pricing, installs, ratings, release notes, screenshots, promo video, Data Safety privacy labels, permissions, reviews, and related apps.

A working Python example for the DataGuru **Google Play Store App Details API**, a Google Play scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/playstore-app/
- Documentation: https://dataguru.cc/documentation/playstore-app/
- Endpoint: `POST https://api.dataguru.cc/api/v1/playstore/app`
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
    "app_bundle_id": "1234567890",
    "app_title": "string",
    "subtitle": "string",
    "app_url": "https://example.com/...",
    "description": "string",
    "developer_name": "string",
    "developer_id": "1234567890",
    "developer_url": "https://example.com/...",
    "developer_website": "string",
    "developer_email": "user@example.com",
    "developer_address": "string",
    "developer_phone": "string",
    "category_genre": "string",
    "genres": [
      "string"
    ],
    "content_age_rating": "string",
    "content_rating_details": [
      "string"
    ],
    "price": {
      "model": "string",
      "paid_price": 0.0,
      "currency": "USD"
    },
    "in_app_purchase_range": "string",
    "contains_ads": false,
    "required_android_version": "string"
  },
  "metrics_and_releases": {
    "star_rating": 0.0,
    "total_rating_count": 0,
    "total_review_count": 0,
    "rating_breakdown": {},
    "download_bracket": "string",
    "min_installs": 0,
    "real_installs": 0,
    "current_version_number": "string",
    "release_date": "2026-01-01T12:00:00Z",
    "last_updated_date": "2026-01-01T12:00:00Z",
    "whats_new_release_notes": "string",
    "download_size_mb": 0.0
  },
  "media_and_privacy": {
    "app_icon_url": "https://example.com/...",
    "header_image_url": "https://example.com/...",
    "preview_screenshots": {
      "phone": [
        "string"
      ],
      "tablet": [
        "string"
      ]
    },
    "video_promo_link": "https://example.com/...",
    "privacy_policy_url": "https://example.com/...",
    "app_privacy_nutrition_labels": {
      "data_used_to_track_you": [
        "string"
      ],
      "data_linked_to_you": [
        "string"
      ],
      "security_practices": [
        "string"
      ]
    },
    "permissions": [
      "string"
    ]
  },
  "about_this_app": {
    "description": "string",
    "short_description": "string",
    "updated_on": "string",
    "tags": [
      "string"
    ]
  },
  "data_safety": {
    "overview": "string",
    "details_url": "https://example.com/...",
    "data_shared": [
      "string"
    ],
    "data_collected": [
      "string"
    ],
    "security_practices": [
      "string"
    ],
    "summary_items": [
      {}
    ]
  },
  "app_support": {
    "website": "string",
    "support_email": "user@example.com",
    "privacy_policy_url": "https://example.com/...",
    "about_developer": {
      "name": "string",
      "email": "user@example.com",
      "address": "string",
      "phone": "string"
    }
  },
  "reviews": {
    "user_reviews": [
      {}
    ]
  },
  "more_by_developer": [
    {}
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
