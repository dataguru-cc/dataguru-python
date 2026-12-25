# PitchBook Profile Search API: Python example

Search PitchBook by company, investor or firm name and get matching profiles with their type, PitchBook ID, profile URL and logo.

A working Python example for the DataGuru **PitchBook Profile Search API**, a PitchBook scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pitchbook-profile-search/
- Documentation: https://dataguru.cc/documentation/pitchbook-profile-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/profiles/search`
- Price: $0.0031 per successful request ($3.10 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of profiles to return from the page (1-15). Default: `15`. |
| `page` | integer | no | Results page to return (15 profiles per page). Default: `1`. |
| `query` | string | yes | Company, investor or firm name, e.g. "stripe" |

## Response

Top-level fields: `query`, `page`, `total_pages`, `results_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "stripe",
  "page": 1,
  "total_pages": 8,
  "results_count": 15,
  "results": [
    {
      "position": 1,
      "name": "Stripe Theory",
      "profile_type": "Company",
      "profile_kind": "company",
      "pitchbook_id": "439834-78",
      "url": "https://pitchbook.com/profiles/company/439834-78",
      "logo": "https://image.pitchbook.com/llGaQS51jLDbvGoisogvTOq35qI1785304888993_200x200"
    },
    {
      "position": 2,
      "name": "Stripe Communications",
      "profile_type": "Company",
      "profile_kind": "company",
      "pitchbook_id": "144558-37",
      "url": "https://pitchbook.com/profiles/company/144558-37",
      "logo": "https://image.pitchbook.com/0Jsg5eWOQYbBxfffq2BLiSlDz9Q1682670529792_200x200"
    },
    {
      "position": 3,
      "name": "Stripe",
      "profile_type": "Company",
      "profile_kind": "company",
      "pitchbook_id": "54782-29",
      "url": "https://pitchbook.com/profiles/company/54782-29",
      "logo": "https://image.pitchbook.com/myiyrcWQFQ4FmsDfgLyHzNw9QYK1769706917290_200x200"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook Profile Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/profiles/search" \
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
