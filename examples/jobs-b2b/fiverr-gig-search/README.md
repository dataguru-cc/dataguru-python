# Fiverr Gig Search API: Python example

Search Fiverr gigs by keyword and get matching services with titles, starting prices, delivery times, ratings, review counts, images, attributes and seller details.

A working Python example for the DataGuru **Fiverr Gig Search API**, a Fiverr scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/fiverr-gig-search/
- Documentation: https://dataguru.cc/documentation/fiverr-gig-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/fiverr/gigs/search`
- Price: $0.0013 per successful request ($1.30 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of gigs to return (up to 96). Default: `24`. |
| `query` | string | yes | Service keywords, e.g. "logo design" |

## Response

Top-level fields: `query`, `search_url`, `total_results`, `returned_results`, `category`, `sub_category`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "logo design",
  "search_url": "https://www.fiverr.com/search/gigs?query=logo%20design",
  "total_results": 352475,
  "returned_results": 24,
  "category": "Graphics & Design",
  "sub_category": "Logo Design",
  "results": [
    {
      "gig_id": "139772236",
      "title": "create a modern minimalist logo design for your brand",
      "url": "https://www.fiverr.com/farnaz_designer/do-modern-minimalist-logo-design",
      "price": 20,
      "currency": "USD",
      "delivery_days": 5,
      "packages_count": 3,
      "rating": 4.93,
      "reviews_count": 1818,
      "image": "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/139772236/original/2cfe6862f70011b7cd182814b8a82d03b012acd1.jpg",
      "images": [
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/139772236/original/2cfe6862f70011b7cd182814b8a82d03b012acd1.jpg",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs2/139772236/original/d0ed826470a211df64e75e174e7e74e51ed703d9.jpg",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs3/139772236/original/706f348f44f7991332b171e383e61aa033633ec4.jpg"
      ],
      "is_pro": false,
      "is_promoted": false,
      "is_fiverr_choice": false,
      "offers_consultation": false,
      "category_id": 3,
      "sub_category_id": 49,
      "attributes": {
        "style": [
          "flat_minimalist"
        ],
        "logo_type": [
          "wordmark",
          "pictorial",
          "abstract"
        ],
        "file_format": [
          "ai",
          "jpg",
          "pdf",
          "png",
          "psd"
        ]
      },
      "seller": {
        "username": "farnaz_designer",
        "display_name": "Farnaz",
        "url": "https://www.fiverr.com/farnaz_designer",
        "level": "Level 2",
        "country_code": "PK",
        "is_online": false,
        "rating": 4.91,
        "reviews_count": 1872,
        "languages": [
          "en",
          "ur",
          "de",
          "it",
          "fr"
        ],
        "hourly_rate": null,
        "image": "https://fiverr-res.cloudinary.com/t_profile_thumb,q_auto,f_auto/attachments/profile/photo/e580590ac99e5d1ebe993ef8d11dc124-1781217584120/2cef79e5-0b64-418b-bedf-fcbb82e6e7c8.jpg"
      },
      "position": 6
    },
    {
      "gig_id": "38884985",
      "title": "create custom business logo design and branding kit",
      "url": "https://www.fiverr.com/bilalhaider23/design-professional-logo-design",
      "price": 35,
      "currency": "USD",
      "delivery_days": 2,
      "packages_count": 3,
      "rating": 4.76,
      "reviews_count": 12703,
      "image": "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/38884985/original/e6d0ddf05d4763dfd57cbcdcf619a6596435bdd3.png",
      "images": [
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/38884985/original/e6d0ddf05d4763dfd57cbcdcf619a6596435bdd3.png",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs2/38884985/original/95b06faaed3f91617de2c12397c9a8886f00e5ca.png",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs3/38884985/original/aaeaa84c2fb4b18112a19d187b08051ba8d37134.png"
      ],
      "is_pro": false,
      "is_promoted": false,
      "is_fiverr_choice": false,
      "offers_consultation": true,
      "category_id": 3,
      "sub_category_id": 49,
      "attributes": {
        "style": [
          "hand_drawn"
        ],
        "logo_type": [
          "monogram",
          "wordmark",
          "pictorial"
        ],
        "file_format": [
          "ai",
          "jpg",
          "pdf",
          "png",
          "psd"
        ]
      },
      "seller": {
        "username": "bilalhaider23",
        "display_name": "Bilal H.",
        "url": "https://www.fiverr.com/bilalhaider23",
        "level": "Top Rated",
        "country_code": "PK",
        "is_online": true,
        "rating": 4.88,
        "reviews_count": 14512,
        "languages": [
          "en",
          "ar",
          "fr",
          "hi",
          "ur"
        ],
        "hourly_rate": 40.0,
        "image": "https://fiverr-res.cloudinary.com/t_profile_thumb,q_auto,f_auto/attachments/profile/photo/e43d761979556c510d45a784cfa2a56d-1788204881659/97db704d-2bf7-4938-8768-185807d657f5.jpg"
      },
      "position": 19
    },
    {
      "gig_id": "446990038",
      "title": "create hand drawn, vintage logo design and brand identity",
      "url": "https://www.fiverr.com/str_digo/create-a-hand-drawn-retro-badge-vintage-logo-design",
      "price": 45,
      "currency": "USD",
      "delivery_days": 1,
      "packages_count": 3,
      "rating": 4.87,
      "reviews_count": 963,
      "image": "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/446990038/original/b894a573446bfab9373fad168570c5ef73e960c0.jpg",
      "images": [
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs/446990038/original/b894a573446bfab9373fad168570c5ef73e960c0.jpg",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs2/446990038/original/fef1529954d662049c7bab1d65ca303d5d0110ef.jpg",
        "https://fiverr-res.cloudinary.com/t_main1,q_auto,f_auto/gigs3/446990038/original/385d0c025a0edea4ee85a165648e73922c86053c.jpg"
      ],
      "is_pro": false,
      "is_promoted": false,
      "is_fiverr_choice": false,
      "offers_consultation": true,
      "category_id": 3,
      "sub_category_id": 49,
      "attributes": {
        "style": [
          "hand_drawn"
        ],
        "logo_type": [
          "pictorial",
          "mascot",
          "emblem"
        ],
        "file_format": [
          "ai",
          "jpg",
          "pdf",
          "png",
          "psd"
        ]
      },
      "seller": {
        "username": "str_digo",
        "display_name": "Digo",
        "url": "https://www.fiverr.com/str_digo",
        "level": "Top Rated",
        "country_code": "ID",
        "is_online": true,
        "rating": 4.98,
        "reviews_count": 3498,
        "languages": [
          "es",
          "fr",
          "de",
          "en",
          "id"
        ],
        "hourly_rate": null,
        "image": "https://fiverr-res.cloudinary.com/t_profile_thumb,q_auto,f_auto/attachments/profile/photo/1d2aa09fc3ae0098a92e3ea9a9c54d30-1753007193623/3b87b26f-3bc3-4c92-871f-c5abde436f31.jpeg"
      },
      "position": 24
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Fiverr Gig Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/fiverr/gigs/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "logo design"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
