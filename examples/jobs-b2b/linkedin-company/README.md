# LinkedIn Company API: Python example

Scrape a LinkedIn company page for name, website, industry, headquarters, size, employee count and affiliated pages.

A working Python example for the DataGuru **LinkedIn Company API**, a LinkedIn scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/linkedin-company/
- Documentation: https://dataguru.cc/documentation/linkedin-company/
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/company`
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
| `company_url` | string | yes | LinkedIn company URL or vanity slug, e.g. https://www.linkedin.com/company/stripe |

## Response

Top-level fields: `company_page`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "company_page": {
    "vanity_name": "hubspot",
    "official_company_name": "HubSpot",
    "website": "https://hubspot.com",
    "industry": "Software Development",
    "headquarters_address": "Cambridge, Massachusetts",
    "founded_year": 2006,
    "company_type": "Public Company",
    "company_size_bracket": "5,001-10,000 employees",
    "exact_employee_count_on_linkedin": 15036,
    "follower_count": 1799554,
    "employee_headcount_growth_rate_pct": "",
    "specialties": [
      "inbound marketing",
      "marketing",
      "internet marketing",
      "online marketing",
      "web marketing"
    ],
    "affiliated_pages": [
      "HubSpot For Startups",
      "HubSpot for Developers",
      "CX Spotlight",
      "HubSpot Help",
      "Inbound.org Career Center"
    ],
    "slogan": "The agentic customer platform to scale your business.",
    "description": "HubSpot is a leading agentic customer platform that provides software and support to help businesses grow better. Our platform includes marketing, sales, service, and website management products that start free and scale to meet our customers’ needs at any stage of growth. Today, thousands of customers around the world use our powerful and easy-to-use tools and integrations to attract, engage…",
    "logo_url": "https://media.licdn.com/dms/image/v2/C4D0BAQF8H-SLmMDZlA/company-logo_200_200/company-logo_200_200/0/1646683330132/hubspot_logo?e=2147483647&v=beta&t=pXw0UYR09FB2Ui4cZJFBH0fusw61I3sH1lgXU8YU5Rg",
    "url": "https://www.linkedin.com/company/hubspot"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Company",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/company" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.linkedin.com/company/stripe"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
