# Crunchbase Organization Search API: Python example

Search Crunchbase by company name or keyword and get matching organizations with their Crunchbase URLs, permalinks, short descriptions and logos.

A working Python example for the DataGuru **Crunchbase Organization Search API**, a Crunchbase scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/crunchbase-organization-search/
- Documentation: https://dataguru.cc/documentation/crunchbase-organization-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/crunchbase/organizations/search`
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
| `limit` | integer | no | Maximum number of organizations to return (1-25). Default: `10`. |
| `query` | string | yes | Company name or keywords, e.g. "stripe" |

## Response

Top-level fields: `query`, `total_matches`, `results_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "stripe",
  "total_matches": 10,
  "results_count": 10,
  "results": [
    {
      "position": 1,
      "name": "Stripe",
      "permalink": "stripe",
      "uuid": "6f83ddd7-d637-61f8-06b2-438a0037605f",
      "url": "https://www.crunchbase.com/organization/stripe",
      "short_description": "Stripe provides financial infrastructure that supports online and in-person payments, billing, money movement, and financial services.",
      "logo": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/82700c1a09d149ef87c707c065d73317",
      "data_facets": [
        "aberdeen",
        "ai_insight",
        "apptopia",
        "bombora",
        "builtwith"
      ]
    },
    {
      "position": 4,
      "name": "Stripe & Stare",
      "permalink": "stripe-stare",
      "uuid": "11b03a89-7b16-498f-a0df-1d6e40a390ac",
      "url": "https://www.crunchbase.com/organization/stripe-stare",
      "short_description": "Stripe & Stare is an online retailer of fashion, sleepwear, and underwear brands.",
      "logo": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/ntarnzmobhsy9ncrkezt",
      "data_facets": [
        "aberdeen",
        "ai_insight",
        "builtwith",
        "company",
        "contact"
      ]
    },
    {
      "position": 5,
      "name": "Stripe-A-Zone",
      "permalink": "stripe-a-zone",
      "uuid": "4403450e-db6e-af54-a625-5602fb873a2a",
      "url": "https://www.crunchbase.com/organization/stripe-a-zone",
      "short_description": "Stripe-A-Zone is a services company into airport marking, parking lot striping, airport pavement markings, and sealcoating.",
      "logo": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/tb9chcrfvbwuqgsoyikj",
      "data_facets": [
        "aberdeen",
        "ai_insight",
        "bombora",
        "builtwith",
        "company"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Crunchbase Organization Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/crunchbase/organizations/search" \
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
- [Crunchbase Organization Details](../../jobs-b2b/crunchbase-organization-details/) (https://dataguru.cc/apis/crunchbase-organization-details/)
