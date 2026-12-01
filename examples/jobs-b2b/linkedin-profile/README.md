# LinkedIn Profile API: Python example

Scrape a public LinkedIn profile for identity, about text, experience, education and published articles.

A working Python example for the DataGuru **LinkedIn Profile API**, a LinkedIn scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/linkedin-profile/
- Documentation: https://dataguru.cc/documentation/linkedin-profile/
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/profile`
- Price: $0.0025 per successful request ($2.50 per 1,000). New accounts get $1.00 of free credit.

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
| `profile_url` | string | yes | Public LinkedIn profile URL or vanity slug, e.g. https://www.linkedin.com/in/williamhgates |

## Response

Top-level fields: `url`, `personal_profile`, `career_timeline`, `skills_and_endorsements`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://example.com/...",
  "personal_profile": {
    "public_identifier": "string",
    "urn": "string",
    "full_name": "string",
    "headline": "string",
    "current_location": "string",
    "industry": "string",
    "summary": "string",
    "profile_picture_url": "https://example.com/...",
    "background_banner_url": "https://example.com/...",
    "contact_details": {
      "public_email": "user@example.com",
      "phone_numbers": [
        "string"
      ],
      "websites": [
        "string"
      ],
      "website_entries": [
        {
          "label": "string",
          "url": "https://example.com/..."
        }
      ],
      "twitter_handle": "string",
      "linkedin_profile_url": "https://example.com/...",
      "address": "string",
      "birthday": "string",
      "instant_messengers": [
        {
          "handle": "string",
          "provider": "string"
        }
      ]
    },
    "follower_count": 0,
    "connection_count": 0,
    "connection_degree": "string"
  },
  "career_timeline": {
    "work_experience": [
      {
        "job_title": "string",
        "company_name": "string",
        "company_url": "https://example.com/...",
        "start_date": "2026-01-01T12:00:00Z",
        "end_date": "2026-01-01T12:00:00Z",
        "duration": "string",
        "location": "string",
        "description_bullets": [
          "string"
        ]
      }
    ],
    "education": [
      {
        "school_name": "string",
        "degree": "string",
        "field_of_study": "string",
        "start_year": 0,
        "end_year": 0,
        "grade": "string",
        "activities": "string"
      }
    ]
  },
  "skills_and_endorsements": {
    "skills": [
      {
        "skill_name": "string",
        "endorsement_count": 0
      }
    ],
    "certifications": [
      {
        "name": "string",
        "credential_id": "1234567890",
        "issued_date": "2026-01-01T12:00:00Z",
        "issuing_authority": "string"
      }
    ],
    "licenses": [
      {}
    ],
    "volunteer_experience": [
      {
        "role": "string",
        "organization": "string",
        "duration": "string"
      }
    ],
    "languages": [
      "string"
    ],
    "projects": [
      {
        "name": "string",
        "start_date": "2026-01-01T12:00:00Z",
        "end_date": "2026-01-01T12:00:00Z",
        "description": "string"
      }
    ],
    "organizations": [
      {
        "name": "string",
        "role": "string"
      }
    ],
    "services": [
      "string"
    ],
    "recommendations": [
      {
        "author": "string",
        "text": "string"
      }
    ],
    "published_articles": [
      "string"
    ],
    "patents": [
      "string"
    ],
    "honors_awards": [
      "string"
    ]
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://www.linkedin.com/in/<profile>"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
