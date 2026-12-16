# Fiverr Gig Details API: Python example

Get a Fiverr gig from its URL, including description, packages with prices and delivery times, gallery, FAQ, tags, rating breakdown, recent reviews and the seller's profile.

A working Python example for the DataGuru **Fiverr Gig Details API**, a Fiverr scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/fiverr-gig-details/
- Documentation: https://dataguru.cc/documentation/fiverr-gig-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/fiverr/gigs/details`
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
| `gig_url` | string | yes | Full Fiverr gig URL (e.g. https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design). |

## Response

Top-level fields: `gig_id`, `title`, `url`, `category`, `sub_category`, `description`, `price`, `currency`, `rating`, `reviews_count`, `orders_in_queue`, `saved_count`, `is_pro`, `packages`, `attributes`, `images`, `videos`, `faq`, `tags`, `summary`, `seller`, `reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "gig_id": "115722335",
  "title": "create minimalist logo design for your business",
  "url": "https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design",
  "category": "Graphics & Design",
  "sub_category": "Logo Design",
  "description": "YOU ARE HERE! This simply means that you have a good eye for design :) Are you looking for a Unique Minimalist Logo Design for your brand?\n\nMy name is Nancy and I am a graphic designer based in India. I am an entrepreneur, wife, and mother of a wonderful daughter. I have specialized in logo design and branding since 2018. I love what I do :)\n\nMy Portfolio:\n-…",
  "price": 45.0,
  "currency": "USD",
  "rating": 4.8,
  "reviews_count": 12706,
  "orders_in_queue": 75,
  "saved_count": 14324,
  "is_pro": false,
  "packages": [
    {
      "id": 1,
      "title": "Chimp Pack - For Start-ups",
      "description": "3 Basic logo designs with transparent background",
      "price": 45.0,
      "delivery_days": 3.0,
      "revisions": 3,
      "unlimited_revisions": false,
      "features": [
        "Number of concepts included: 3",
        "Logo transparency",
        "Printable file",
        "Source file"
      ],
      "extra_fast_delivery": {
        "price": 35.0,
        "delivery_days": 1.0
      }
    },
    {
      "id": 2,
      "title": "Monkey Pack - Perfect Choice",
      "description": "4 Creative logo designs + with transparent background, social media kit &.AI .EPS source files",
      "price": 85.0,
      "delivery_days": 3.0,
      "revisions": null,
      "unlimited_revisions": true,
      "features": [
        "Number of concepts included: 4",
        "Logo transparency",
        "Vector file",
        "Printable file",
        "3D mockup"
      ],
      "extra_fast_delivery": {
        "price": 45.0,
        "delivery_days": 1.0
      }
    },
    {
      "id": 3,
      "title": "Gorilla Pack - Needed by Pro",
      "description": "5 Ultra HQ custom designs + Logo source files + Stationery Design + 3D mockup + Social media kit",
      "price": 155.0,
      "delivery_days": 3.0,
      "revisions": null,
      "unlimited_revisions": true,
      "features": [
        "Number of concepts included: 5",
        "Logo transparency",
        "Vector file",
        "Printable file",
        "3D mockup"
      ],
      "extra_fast_delivery": {
        "price": 65.0,
        "delivery_days": 1.0
      }
    }
  ],
  "attributes": {
    "Logo style": [
      "Minimalist"
    ],
    "Logo type": [
      "Pictorial",
      "Abstract",
      "Emblem"
    ],
    "File format": [
      "AI",
      "JPG",
      "PDF",
      "PNG",
      "PSD"
    ]
  },
  "images": [
    "https://fiverr-res.cloudinary.com/images/q_auto,f_auto/gigs/115722335/original/924a5447336ae5d2ad056ac62da33158bc01a1ec/design-minimalist-logo-design.jpg",
    "https://fiverr-res.cloudinary.com/images/q_auto,f_auto/gigs2/115722335/original/54b7357754767895aa3be9ed81bade43937a0be9/design-minimalist-logo-design.jpg",
    "https://fiverr-res.cloudinary.com/images/q_auto,f_auto/gigs3/115722335/original/eba525c0216f943884a2be83d8914bc835cef9a6/design-minimalist-logo-design.jpg"
  ],
  "videos": [
    "https://fiverr-res.cloudinary.com/video/upload/t_fiverr_hd/lk8ug9xlynza3ghifv8y"
  ],
  "faq": [
    {
      "question": "What is included in basic pack?",
      "answer": "In basic package, you will have 3 basic logo designs with 2 revisions and FREE SOURCE FILES TOO."
    },
    {
      "question": "How can I get started ?",
      "answer": "Its much easy ! After selecting best package from my gig, you will encounter some set of questions which will provide me perfect idea about your business/brand/website and ultimately will help me in designing great logo concept."
    },
    {
      "question": "What is Vector/Source Files?",
      "answer": "Source/vector files are the editable versions of the logo design. Generally, it can be opened from adobe illustrator which are highly scalable and used for editing & printing purpose without quality loss."
    }
  ],
  "tags": [
    "modern logo",
    "logo creation",
    "logo design",
    "minimalist logo",
    "logo design business"
  ],
  "summary": [
    "This service offers minimalist logo design for brands seeking clarity and impact.",
    "Clients value fast communication, multiple format options, and strong concept development.",
    "This freelancer demonstrates consistent quality with a 4.8 rating and extensive feedback.",
    "Additional branding scope includes brand identity after logo finalization, with refined rounds.",
    "Niche focus on minimalist, modern logos for varied industries and applications."
  ],
  "seller": {
    "username": "thedesignaffair",
    "display_name": "Nancy C",
    "url": "https://www.fiverr.com/thedesignaffair",
    "one_liner": "Exceptional Graphic Designer",
    "description": "Hi! I am Nancy, a freelance certified graphic designer based in India. I am bit of fun enthusiastic girl who loves hangout, coffees and travel across the globe. I am specialized in logo design and brand identity. I make sure I deliver beautiful and effective designs my service is fast, accurately and on brief. Please read my reviews to know what other clients think of me :)",
    "level": "Top Rated",
    "country_code": "IN",
    "languages": [
      {
        "code": "hi",
        "level": "fluent"
      },
      {
        "code": "en",
        "level": "fluent"
      }
    ],
    "member_since": "2018-08-13",
    "response_time_hours": 1,
    "last_delivery": "2026-12-15",
    "rating": 4.8,
    "reviews_count": 14454,
    "completed_orders": 31563,
    "is_pro": true,
    "is_verified": false,
    "is_on_vacation": false,
    "hourly_rate": 35.0,
    "skills": [
      "Adobe Illustrator",
      "Adobe Photoshop",
      "Logo design",
      "Graphic design",
      "Minimalist logo design"
    ],
    "certifications": [
      {
        "name": "The International English Language Test",
        "issuer": "british Council",
        "year": 2018
      },
      {
        "name": "Become A Graphic Designer",
        "issuer": "Lynda.com",
        "year": 2017
      }
    ],
    "image": "https://fiverr-res.cloudinary.com/image/upload/f_auto,q_auto,t_profile_original/v1/attachments/profile/photo/82bd5f95e0e8fabe2eecae70e93eaeca-1751959988997/750d77fa-8ad5-4dd9-986f-11697d321a24.jpg"
  },
  "reviews": {
    "average_rating": 4.8,
    "total_count": 12706,
    "breakdown": {
      "1": 61,
      "2": 78,
      "3": 163,
      "4": 952,
      "5": 11452
    },
    "communication": 4.8,
    "quality_of_delivery": 4.8,
    "value_for_money": 4.7,
    "recent": [
      {
        "id": "6b060ebd10c197433fe32cdb",
        "rating": 4,
        "comment": "I received a good logo that I'm happy with—it has a solid foundation and is well-executed. The logo was created without an AI. However, you can skip the mockups and social media bundle; for the social media, they just used AI. For the money, someone might say, “What did you expect?” but oh well—still, good work; it met my expectations exactly.\n\nThe only major points of criticism are really the…",
        "username": "nekolove164",
        "country": "Germany",
        "country_code": "DE",
        "date": "2026-11-26T04:52:04",
        "price_range": "$50-$100",
        "order_duration": "6 days",
        "repeat_buyer": false
      },
      {
        "id": "6ad0ad6c4e1a8649a28d0992",
        "rating": 5,
        "comment": "I asked for a logo for a motorcycle app and couldn't really explain what I\nwanted. Nancy figured it out anyway: five directions on the first round, and\none of them was the thing I had in my head but no words for :)\n\nAfter that it was easy. She listens instead of defending her work, and every\nround came back better than the last. At the end I sent her a long list of\nnitpicks and... she went…",
        "username": "j0hn_5mith",
        "country": "Czechia",
        "country_code": "CZ",
        "date": "2026-10-16T05:04:10",
        "price_range": "$50-$100",
        "order_duration": "6 days",
        "repeat_buyer": true
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Fiverr Gig Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/fiverr/gigs/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"gig_url": "https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
