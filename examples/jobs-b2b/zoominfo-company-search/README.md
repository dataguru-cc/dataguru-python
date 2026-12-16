# ZoomInfo Company Search API: Python example

Search ZoomInfo by company name or keyword and get the top matching companies with their ZoomInfo IDs, profile URLs, websites, logos and headquarters, plus the top matching people with job titles and employers.

A working Python example for the DataGuru **ZoomInfo Company Search API**, a ZoomInfo scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/zoominfo-company-search/
- Documentation: https://dataguru.cc/documentation/zoominfo-company-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/zoominfo/companies/search`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `query` | string | yes | Company name or keywords, e.g. "stripe" |

## Response

Top-level fields: `query`, `results_count`, `results`, `people_count`, `people`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "stripe",
  "results_count": 3,
  "results": [
    {
      "position": 1,
      "company_id": "352810353",
      "name": "Stripe",
      "full_name": "Stripe",
      "url": "https://www.zoominfo.com/c/stripe/352810353",
      "website": "https://www.stripe.com",
      "domain": "stripe.com",
      "logo": "https://res.cloudinary.com/zoominfo-com/image/upload/w_120,h_120,c_fit/stripe.com",
      "headquarters": {
        "city": "South San Francisco",
        "state": "California",
        "country": "United States",
        "full": "South San Francisco, California, United States"
      }
    },
    {
      "position": 2,
      "company_id": "114950597",
      "name": "Stripe-a-Zone",
      "full_name": "Stripe-a-Zone Inc",
      "url": "https://www.zoominfo.com/c/stripe-a-zone-inc/114950597",
      "website": "https://www.stripe-a-zone.com",
      "domain": "stripe-a-zone.com",
      "logo": "https://res.cloudinary.com/zoominfo-com/image/upload/w_120,h_120,c_fit/stripe-a-zone.com",
      "headquarters": {
        "city": "Grand Prairie",
        "state": "Texas",
        "country": "United States",
        "full": "Grand Prairie, Texas, United States"
      }
    },
    {
      "position": 3,
      "company_id": "5000200139",
      "name": "Stripes Beauty",
      "full_name": "Stripes Beauty",
      "url": "https://www.zoominfo.com/c/stripes-beauty/5000200139",
      "website": "https://www.stripesbeauty.com",
      "domain": "stripesbeauty.com",
      "logo": "https://res.cloudinary.com/zoominfo-com/image/upload/w_120,h_120,c_fit/stripesbeauty.com",
      "headquarters": {
        "city": "Beverly Hills",
        "state": "California",
        "country": "United States",
        "full": "Beverly Hills, California, United States"
      }
    }
  ],
  "people_count": 3,
  "people": [
    {
      "position": 1,
      "person_id": "816280103",
      "name": "Tim Stripe",
      "first_name": "Tim",
      "last_name": "Stripe",
      "job_title": "Co President",
      "company_name": "Grand Pacific Resorts",
      "country": "United States",
      "picture": null,
      "url": "https://www.zoominfo.com/p/Tim-Stripe/816280103"
    },
    {
      "position": 2,
      "person_id": "10087423374",
      "name": "Chris Stripe",
      "first_name": "Chris",
      "last_name": "Stripe",
      "job_title": "Chief Executive Officer",
      "company_name": "Guthrie County Hospital",
      "country": "United States",
      "picture": null,
      "url": "https://www.zoominfo.com/p/Chris-Stripe/10087423374"
    },
    {
      "position": 3,
      "person_id": "17435815619",
      "name": "Diane Stripe",
      "first_name": "Diane",
      "last_name": "Stripe",
      "job_title": "President",
      "company_name": "Mahwah Museum",
      "country": "United States",
      "picture": null,
      "url": "https://www.zoominfo.com/p/Diane-Stripe/17435815619"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "ZoomInfo Company Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zoominfo/companies/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "stripe"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
