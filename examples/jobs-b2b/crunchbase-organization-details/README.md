# Crunchbase Organization Details API: Python example

Get a company's Crunchbase profile from its Crunchbase organization URL, including description, website, headquarters, industries, employee range, rank, founders, key people, funding rounds, investors, investments, acquisitions, similar companies, news and contact links.

A working Python example for the DataGuru **Crunchbase Organization Details API**, a Crunchbase scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/crunchbase-organization-details/
- Documentation: https://dataguru.cc/documentation/crunchbase-organization-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/crunchbase/organizations/details`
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
| `organization_url` | string | yes | Full Crunchbase organization URL (e.g. https://www.crunchbase.com/organization/stripe). |

## Response

Top-level fields: `permalink`, `uuid`, `name`, `legal_name`, `url`, `short_description`, `description`, `website`, `logo`, `operating_status`, `ipo_status`, `employee_count`, `last_funding_type`, `headquarters`, `location_groups`, `industries`, `industry_groups`, `tags`, `hubs`, `rank`, `contact`, `social_links`, `founders`, `counts`, `funding_rounds`, `investors`, `investments`, `acquisitions`, `sub_organizations`, `exits`, `key_people`, `board_and_advisors`, `similar_companies`, `products`, `technology`, `news`, `awards`, `partnerships`, `product_launches`, `key_employee_changes`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "permalink": "https://example.com/...",
  "uuid": "1234567890",
  "name": "string",
  "legal_name": "string",
  "url": "https://example.com/...",
  "short_description": "string",
  "description": "string",
  "website": "string",
  "logo": "string",
  "operating_status": "string",
  "ipo_status": "string",
  "employee_count": "string",
  "last_funding_type": "string",
  "headquarters": {
    "city": "string",
    "region": "string",
    "country": "string",
    "continent": "string",
    "full": "string"
  },
  "location_groups": [
    "string"
  ],
  "industries": [
    "string"
  ],
  "industry_groups": [
    "string"
  ],
  "tags": [
    "string"
  ],
  "hubs": [
    "string"
  ],
  "rank": {
    "crunchbase_rank": 0,
    "company_rank": 0,
    "rank_change_90d": 0.0
  },
  "contact": {
    "email": "user@example.com",
    "phone": "string"
  },
  "social_links": {
    "linkedin": "string",
    "twitter": "string",
    "facebook": "string"
  },
  "founders": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string"
    }
  ],
  "counts": {
    "funding_rounds": 0,
    "investors": 0,
    "lead_investors": 0,
    "investments": 0,
    "lead_investments": 0,
    "acquisitions": 0,
    "sub_organizations": 0,
    "current_employee_profiles": 0,
    "board_and_advisors": 0,
    "contacts": 0
  },
  "funding_rounds": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "investment_type": "string",
      "num_investors": 0,
      "lead_investors": [
        {
          "name": "string",
          "permalink": "https://example.com/...",
          "url": "https://example.com/...",
          "image": "string"
        }
      ]
    }
  ],
  "investors": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "is_lead_investor": false,
      "funding_round": "string"
    }
  ],
  "investments": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "funding_round": "string"
    }
  ],
  "acquisitions": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string"
    }
  ],
  "sub_organizations": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "ownership_type": "string"
    }
  ],
  "exits": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "short_description": "string"
    }
  ],
  "key_people": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "title": "string",
      "started_on": "string"
    }
  ],
  "board_and_advisors": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "role": "string"
    }
  ],
  "similar_companies": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string"
    }
  ],
  "products": [
    {
      "name": "string",
      "description": "string"
    }
  ],
  "technology": {
    "monthly_website_visits": 0.0,
    "website_visits_change_pct": 0.0,
    "app_downloads": 0.0,
    "num_technologies_used": 0,
    "num_software_products_used": 0,
    "technologies": [
      {
        "name": "string",
        "categories": [
          "string"
        ]
      }
    ],
    "software_used": [
      "string"
    ]
  },
  "news": [
    {
      "title": "string",
      "publisher": "string",
      "author": "string",
      "url": "https://example.com/...",
      "date": "2026-01-01T12:00:00Z"
    }
  ],
  "awards": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "partnerships": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "product_launches": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "key_employee_changes": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "layoffs": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "offices": [
    {
      "description": "string",
      "opening_date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Crunchbase Organization Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/crunchbase/organizations/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"organization_url": "https://www.crunchbase.com/organization/stripe"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
