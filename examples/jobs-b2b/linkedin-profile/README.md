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
  "personal_profile": {
    "public_identifier": "reidhoffman",
    "urn": "",
    "full_name": "Reid Hoffman",
    "headline": "My current priority is investing in and building with AI to benefit humanity.",
    "current_location": "United States",
    "industry": "",
    "summary": "My current priority is investing in and building with AI to benefit humanity. Recently…",
    "profile_picture_url": "https://media.licdn.com/dms/image/v2/D5603AQHW7wKzPb3DAg/profile-displayphoto-shrink_200_200/profile-displayphoto-shrink_200_200/0/1718216204174?e=2147483647&v=beta&t=_CCpDriOmxYQ2dvuyVwU7D63RyTduLzslIJTP75N9eQ",
    "background_banner_url": "https://media.licdn.com/dms/image/v2/D4D16AQFCaHSy0bruvQ/profile-displaybackgroundimage-shrink_200_800/B4DZ_Y6OsjI4AQ-/0/1786050571455?e=2147483647&v=beta&t=eZj9g3rJdy_KaNXM_P2JBZCr0XYNAssMpqNESiEmIrU",
    "contact_details": {
      "public_email": "",
      "phone_numbers": [],
      "websites": [
        "https://www.superagency.ai/"
      ],
      "website_entries": [
        {
          "label": "Other",
          "url": "https://www.superagency.ai/"
        }
      ],
      "twitter_handle": "",
      "linkedin_profile_url": "https://www.linkedin.com/in/reidhoffman",
      "address": "United States, US",
      "birthday": "",
      "instant_messengers": []
    },
    "follower_count": 2807765,
    "connection_count": 500,
    "connection_degree": ""
  },
  "career_timeline": {
    "work_experience": [
      {
        "job_title": "",
        "company_name": "Inflectionai",
        "company_url": "https://www.linkedin.com/company/inflectionai",
        "start_date": "",
        "end_date": "",
        "duration": "",
        "location": "Palo Alto, California, United States",
        "description_bullets": []
      },
      {
        "job_title": "",
        "company_name": "Greylock Partners",
        "company_url": "https://www.linkedin.com/company/greylockpartners",
        "start_date": "",
        "end_date": "",
        "duration": "",
        "location": "Seattle, Washington, United States",
        "description_bullets": []
      }
    ],
    "education": [
      {
        "school_name": "Università degli Studi di Perugia",
        "degree": "",
        "field_of_study": "",
        "start_year": 2024,
        "end_year": 2024,
        "grade": "",
        "activities": ""
      }
    ]
  },
  "skills_and_endorsements": {
    "skills": [],
    "certifications": [],
    "licenses": [],
    "volunteer_experience": [],
    "languages": [],
    "projects": [],
    "organizations": [],
    "services": [],
    "recommendations": [
      {
        "author": "Mike Maples, Jr",
        "text": "One of the finest people I’ve ever known in business or any field. An exemplar of Silicon Valley at its best. Many know Reid for his success and talent, but he is an equally great person. A rare example of someone who can engage in a discussion and set his ego and self-interest completely aside. Many would like to think they can do this as well, but Reid is as good as I have seen when it comes to…"
      },
      {
        "author": "Mike Maples, Jr",
        "text": "In spite of his achievements and respect in the tech industry, Reid was one of the first people who spent time with me when I moved to Silicon Valley. As a former enterprise software entrepreneur, I learned a ton from him about what it takes to succeed in the consumer side of things. Since that time I have come to learn that he is an even better person than businessman....he is one of the few…"
      }
    ],
    "published_articles": [
      "The AI Night Shift",
      "Going deep on China",
      "Humanity, society, industry.",
      "Invention isn't the only bottleneck",
      "What can we do if the economy grows?"
    ],
    "patents": [],
    "honors_awards": [
      "Sigillum Magnum",
      "Member, Academy of Arts and Sciences",
      "Marshall Medal",
      "CBE",
      "Global Benefactor"
    ]
  },
  "url": "https://www.linkedin.com/in/reidhoffman",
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
