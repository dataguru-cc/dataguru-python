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
    "employer_id": 9079,
    "name": "Google",
    "legal_name": "Google Inc.",
    "url": "https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm",
    "website": "https://goo.gle/4ehVuXi",
    "headquarters": "Mountain View, CA",
    "size": "10000+ Employees",
    "industry": "Internet & Web Services",
    "sector": "Information Technology",
    "description": "Since our founding in 1998, Google has grown by leaps and bounds. Starting from two computer science students in a university dorm room, we now have over a hundred thousand employees and over one hundred offices around the world. These Googlers build products that help create opportunities for everyone, whether down the street or across the globe. So whether you want to be a part of developing…",
    "logo": "https://media.glassdoor.com/sql/9079/google-squarelogo-1441130773284.png"
  },
  "review_count": 51423,
  "all_review_count": 74399,
  "rated_review_count": 55331,
  "ratings": {
    "overall": 4.3,
    "career_opportunities": 4.2,
    "compensation_and_benefits": 4.5,
    "culture_and_values": 4.2,
    "diversity_and_inclusion": 4.3,
    "senior_management": 3.8,
    "work_life_balance": 4.2,
    "recommend_to_friend": 0.87,
    "ceo_approval": 0.83,
    "positive_business_outlook": 0.82
  },
  "rating_distribution": {
    "overall": {
      "1": 455,
      "2": 500,
      "3": 2080,
      "4": 5764,
      "5": 10510
    },
    "career_opportunities": {
      "1": 412,
      "2": 593,
      "3": 1678,
      "4": 2801,
      "5": 5240
    },
    "compensation_and_benefits": {
      "1": 202,
      "2": 191,
      "3": 873,
      "4": 2603,
      "5": 6626
    },
    "culture_and_values": {
      "1": 464,
      "2": 523,
      "3": 1411,
      "4": 2529,
      "5": 5449
    },
    "diversity_and_inclusion": {
      "1": 379,
      "2": 389,
      "3": 1115,
      "4": 2330,
      "5": 6036
    },
    "senior_management": {
      "1": 837,
      "2": 857,
      "3": 1874,
      "4": 2578,
      "5": 4083
    },
    "work_life_balance": {
      "1": 416,
      "2": 533,
      "3": 1499,
      "4": 2514,
      "5": 5314
    },
    "recommend_to_friend": {
      "recommend": 7025,
      "would_not_recommend": 1233
    }
  },
  "ceo": {
    "name": "Sundar Pichai",
    "title": "CEO",
    "photo": "https://media.glassdoor.com/people/sql/9079/google-sundar-pichai.png"
  },
  "reviews_last_7_days": 38,
  "reviews_last_30_days": 171,
  "reviews": [
    {
      "review_id": "105562541",
      "title": "Great perks, but not as progressive as you think.",
      "rating": 3,
      "date": "2026-09-12T23:21:41.450",
      "job_title": "Account Strategist",
      "location": null,
      "is_current_employee": true,
      "employment_status": "regular",
      "years_employed": 0,
      "pros": "food, amenities, large networking opportunities, strong resume builder. Nice offices. Employees are willing to help and share knowledge.",
      "cons": "Sales at Google is a highly gamified, strictly metrics driven role focused on checking off boxes, and toxic middle managers will frequently remind you of that . It is jarring how retrogressive the method for tracking productivity is at company that strives to be forward thinking. There is little room for original thinking, creativity, or unique perspectives in this role. The goals are not…",
      "advice_to_management": "Do you ever ask yourselves why it is this difficult to sell a good product? (which Google is.) I've had an easier time selling inferior products at other companies, simply because clients liked us more.\n\nI find it hard to believe upper management isn't aware of the reputation Google Strategists have to clients and agencies. Their suspicion of strategists is a result of contradictory goals that…",
      "ratings": {
        "overall": 3,
        "career_opportunities": 5,
        "compensation_and_benefits": 3,
        "culture_and_values": 3,
        "diversity_and_inclusion": 4,
        "senior_management": 2,
        "work_life_balance": 3
      },
      "recommends": "negative",
      "ceo_approval": "no opinion",
      "business_outlook": "positive",
      "helpful_count": 8,
      "not_helpful_count": 0,
      "featured": false,
      "employer_responses": []
    },
    {
      "review_id": "105903018",
      "title": "Free lunch and autonomy can't offset toxic environment",
      "rating": 2,
      "date": "2026-10-08T17:50:26.770",
      "job_title": "Customer Engineer II",
      "location": "Chicago, IL",
      "is_current_employee": true,
      "employment_status": "regular",
      "years_employed": 2,
      "pros": "Enjoy a complimentary lunch while you're in the office. Experience self-service autonomy and a diverse range of things to work on. Connect with key customers and attend high-level executive meetings.",
      "cons": "Coin-operated, short-sighted, extremely chatoic, lacking a unified vision, with zero onboarding, zero work-life balance and unrealistic expectations, poor compensation, poor opportunity for advancement, and bureaucratic. Borderline toxic.",
      "advice_to_management": "Senior leadership prioritizes immediate sales over all else. Customer success is only tangental to signing a big contract to make the boat payment. The entire organization is obsessed with OKRs and lacks interest in team and career development. If objectives don't align with another team, there's no resolution path, no escalations, and absolutely no long-term plan.",
      "ratings": {
        "overall": 2,
        "career_opportunities": 1,
        "compensation_and_benefits": 1,
        "culture_and_values": 1,
        "diversity_and_inclusion": 3,
        "senior_management": 2,
        "work_life_balance": 1
      },
      "recommends": "negative",
      "ceo_approval": null,
      "business_outlook": "neutral",
      "helpful_count": 5,
      "not_helpful_count": 0,
      "featured": false,
      "employer_responses": []
    },
    {
      "review_id": "106365153",
      "title": "Great compensation and benefits, but team dynamics vary",
      "rating": 4,
      "date": "2026-11-18T10:26:30.067",
      "job_title": "Software Engineer",
      "location": "Mountain View, CA",
      "is_current_employee": true,
      "employment_status": "regular",
      "years_employed": 0,
      "pros": "Competitive compensation, excellent benefits, and strong brand recognition.\n\nOpportunity to work alongside incredibly talented and intelligent people.\n\nAccess to world-class technology, infrastructure, and internal resources.\n\nExposure to large-scale, technically challenging projects.\n\nStrong career opportunities and professional networking potential.",
      "cons": "Your experience is heavily dependent on your team and manager.\n\nMentorship and onboarding can be inadequate, especially for early-career engineers.\n\nPerformance expectations are not always accompanied by adequate guidance or support.\n\nInternal politics and team dynamics can negatively impact career growth.\n\nManagement can be quick to criticize performance without addressing the underlying factors…",
      "advice_to_management": "Invest more time in developing employees rather than simply evaluating them. Managers should be held accountable for the quality of mentorship, onboarding, task allocation, and professional development they provide.\n\nCreate an environment where employees feel comfortable asking questions and making mistakes without fearing negative repercussions. Performance management should prioritize…",
      "ratings": {
        "overall": 4,
        "career_opportunities": 4,
        "compensation_and_benefits": 4,
        "culture_and_values": 4,
        "diversity_and_inclusion": 4,
        "senior_management": 5,
        "work_life_balance": 5
      },
      "recommends": "positive",
      "ceo_approval": "approve",
      "business_outlook": "positive",
      "helpful_count": 0,
      "not_helpful_count": 0,
      "featured": false,
      "employer_responses": []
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
