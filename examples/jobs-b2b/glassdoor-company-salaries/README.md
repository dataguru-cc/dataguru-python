# Glassdoor Company Salaries API: Python example

Get a company's Glassdoor salary report from its Glassdoor URL, with base and total pay percentiles for its most-reported job titles, salary counts and company profile.

A working Python example for the DataGuru **Glassdoor Company Salaries API**, a Glassdoor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/glassdoor-company-salaries/
- Documentation: https://dataguru.cc/documentation/glassdoor-company-salaries/
- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/salaries`
- Price: $0.0038 per successful request ($3.80 per 1,000). New accounts get $1.00 of free credit.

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
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm). The company's Reviews, Interview or Overview page URL also works. |

## Response

Top-level fields: `company`, `location`, `pay_period`, `salary_count`, `job_title_count`, `salaries`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "company": {
    "employer_id": 9079,
    "name": "Google",
    "legal_name": "Google Inc.",
    "url": "https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm",
    "website": "https://goo.gle/4ehVuXi",
    "headquarters": "Mountain View, CA",
    "size": "10000+ Employees",
    "industry": "Internet & Web Services",
    "sector": "Information Technology",
    "description": "Since our founding in 1998, Google has grown by leaps and bounds. Starting from two computer science students in a university dorm room, we now have over a hundred thousand employees and over one hundred offices around the world. These Googlers build products that help create opportunities for everyone, whether down the street or across the globe. So whether you want to be a part of developing…",
    "logo": "https://media.glassdoor.com/sql/9079/google-squarelogo-1441130773284.png"
  },
  "location": "United States",
  "pay_period": "annual",
  "salary_count": 197635,
  "job_title_count": 9453,
  "salaries": [
    {
      "job_title": "Software Engineer",
      "job_title_id": 4279,
      "salary_count": 51672,
      "currency": "USD",
      "base_pay": {
        "p10": 144297.03,
        "p25": 158855.54,
        "p50": 176776.22,
        "p75": 196718.56,
        "p90": 216566.01
      },
      "total_pay": {
        "p10": 208646.9,
        "p25": 242066.58,
        "p50": 287724.28,
        "p75": 351875.19,
        "p90": 419600.96
      },
      "median_base_pay": 176776.22,
      "median_total_pay": 287724.28,
      "most_recent": "2026-12-10T17:31:48.447"
    },
    {
      "job_title": "Senior Software Engineer",
      "job_title_id": 17959,
      "salary_count": 3899,
      "currency": "USD",
      "base_pay": {
        "p10": 183147.29,
        "p25": 201267.74,
        "p50": 223531.11,
        "p75": 248257.16,
        "p90": 272819.54
      },
      "total_pay": {
        "p10": 294007.56,
        "p25": 344621.54,
        "p50": 414669.51,
        "p75": 515850.92,
        "p90": 622602.81
      },
      "median_base_pay": 223531.11,
      "median_total_pay": 414669.51,
      "most_recent": "2026-12-09T05:57:15.610"
    },
    {
      "job_title": "Program Manager",
      "job_title_id": 61502,
      "salary_count": 2545,
      "currency": "USD",
      "base_pay": {
        "p10": 137272.75,
        "p25": 154437.26,
        "p50": 176056.47,
        "p75": 200702.08,
        "p90": 225797.76
      },
      "total_pay": {
        "p10": 198328.02,
        "p25": 233388.04,
        "p50": 281324.18,
        "p75": 348076.87,
        "p90": 418437.67
      },
      "median_base_pay": 176056.47,
      "median_total_pay": 281324.18,
      "most_recent": "2026-12-07T15:34:11.933"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Glassdoor Company Salaries",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/glassdoor/companies/salaries" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
- [Crunchbase Organization Details](../../jobs-b2b/crunchbase-organization-details/) (https://dataguru.cc/apis/crunchbase-organization-details/)
