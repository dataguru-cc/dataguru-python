# PitchBook Profile Details API: Python example

Get a company, investor or fund profile from its PitchBook profile URL, including description, quick facts, website, headquarters, industries and verticals, funding rounds, investors, investments and acquisitions, exits, competitors, subsidiaries, patents, related news and FAQs.

A working Python example for the DataGuru **PitchBook Profile Details API**, a PitchBook scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pitchbook-profile-details/
- Documentation: https://dataguru.cc/documentation/pitchbook-profile-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/profiles/details`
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
| `profile_url` | string | yes | Full PitchBook profile URL (e.g. https://pitchbook.com/profiles/company/54782-29). |

## Response

Top-level fields: `url`, `pitchbook_id`, `profile_kind`, `name`, `logo`, `description`, `overview`, `website`, `social_links`, `verticals`, `corporate_office`, `phone`, `address`, `general_information`, `funding_rounds`, `competitors`, `investors`, `investments`, `affiliates`, `patents`, `exits`, `funds`, `co_investors`, `benchmark`, `related_news`, `related_research`, `faqs`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://example.com/...",
  "pitchbook_id": "1234567890",
  "profile_kind": "string",
  "name": "string",
  "logo": "string",
  "description": "string",
  "overview": {},
  "website": "string",
  "social_links": {},
  "verticals": [
    "string"
  ],
  "corporate_office": [
    "string"
  ],
  "phone": "string",
  "address": {
    "street": "string",
    "city": "string",
    "region": "string",
    "postal_code": "string",
    "country": "string"
  },
  "general_information": {},
  "funding_rounds": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "competitors": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "investors": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "investments": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "affiliates": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "patents": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "exits": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "funds": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "co_investors": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "benchmark": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "related_news": [
    {
      "title": "string",
      "summary": "string",
      "date": "2026-01-01T12:00:00Z",
      "url": "https://example.com/...",
      "image": "string"
    }
  ],
  "related_research": [
    {
      "title": "string",
      "date": "2026-01-01T12:00:00Z",
      "url": "https://example.com/..."
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook Profile Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/profiles/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://pitchbook.com/profiles/company/54782-29"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
