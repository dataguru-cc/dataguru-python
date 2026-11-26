# Glassdoor Company Reviews API: Python example

Get a company's Glassdoor employee ratings from its Glassdoor URL, including overall and category ratings, rating distributions, CEO approval, review counts, company profile and featured employee reviews with pros and cons.

A working Python example for the DataGuru **Glassdoor Company Reviews API**, a Glassdoor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/glassdoor-company-reviews/
- Documentation: https://dataguru.cc/documentation/glassdoor-company-reviews/
- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/reviews`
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
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm). The company's Salary, Interview or Overview page URL also works. |

## Response

Top-level fields: `company`, `review_count`, `all_review_count`, `rated_review_count`, `ratings`, `rating_distribution`, `ceo`, `reviews_last_7_days`, `reviews_last_30_days`, `reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "company": {
    "employer_id": 0,
    "name": "string",
    "legal_name": "string",
    "url": "https://example.com/...",
    "website": "string",
    "headquarters": "string",
    "size": "string",
    "industry": "string",
    "sector": "string",
    "description": "string",
    "logo": "string"
  },
  "review_count": 0,
  "all_review_count": 0,
  "rated_review_count": 0,
  "ratings": {
    "overall": 0.0,
    "career_opportunities": 0.0,
    "compensation_and_benefits": 0.0,
    "culture_and_values": 0.0,
    "diversity_and_inclusion": 0.0,
    "senior_management": 0.0,
    "work_life_balance": 0.0,
    "recommend_to_friend": 0.0,
    "ceo_approval": 0.0,
    "positive_business_outlook": 0.0
  },
  "rating_distribution": {
    "overall": {},
    "career_opportunities": {},
    "compensation_and_benefits": {},
    "culture_and_values": {},
    "diversity_and_inclusion": {},
    "senior_management": {},
    "work_life_balance": {},
    "recommend_to_friend": {
      "recommend": 0,
      "would_not_recommend": 0
    }
  },
  "ceo": {
    "name": "string",
    "title": "string",
    "photo": "string"
  },
  "reviews_last_7_days": 0,
  "reviews_last_30_days": 0,
  "reviews": [
    {
      "review_id": "1234567890",
      "title": "string",
      "rating": 0.0,
      "date": "2026-01-01T12:00:00Z",
      "job_title": "string",
      "location": "string",
      "is_current_employee": false,
      "employment_status": "string",
      "years_employed": 0,
      "pros": "string",
      "cons": "string",
      "advice_to_management": "string",
      "ratings": {},
      "recommends": "string",
      "ceo_approval": "string",
      "business_outlook": "string",
      "helpful_count": 0,
      "not_helpful_count": 0,
      "featured": false,
      "employer_responses": [
        {
          "response": "string",
          "date": "2026-01-01T12:00:00Z",
          "responder": "string"
        }
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Glassdoor Company Reviews",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/glassdoor/companies/reviews" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
- [Crunchbase Organization Details](../../jobs-b2b/crunchbase-organization-details/) (https://dataguru.cc/apis/crunchbase-organization-details/)
