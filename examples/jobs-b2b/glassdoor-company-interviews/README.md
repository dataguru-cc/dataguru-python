# Glassdoor Company Interviews API: Python example

Get a company's Glassdoor interview insights from its Glassdoor URL, including average difficulty, experience and source breakdowns, interview counts, company profile and recent interview reports.

A working Python example for the DataGuru **Glassdoor Company Interviews API**, a Glassdoor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/glassdoor-company-interviews/
- Documentation: https://dataguru.cc/documentation/glassdoor-company-interviews/
- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/interviews`
- Price: $0.0045 per successful request ($4.50 per 1,000). New accounts get $1.00 of free credit.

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
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm). The company's Reviews, Salary or Overview page URL also works. |

## Response

Top-level fields: `company`, `interview_count`, `question_count`, `average_difficulty`, `experience_counts`, `source_counts`, `newest_interview_date`, `interviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "company": {
    "employer_id": 9079,
    "name": "Google",
    "legal_name": "Google Inc.",
    "url": "https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm",
    "website": "https://goo.gle/4ehVuXi",
    "headquarters": "Mountain View, CA",
    "size": "10000+ Employees",
    "industry": "Internet & Web Services",
    "sector": "Information Technology",
    "description": "Since our founding in 1998, Google has grown by leaps and bounds. Starting from two computer science students in a university dorm room, we now have over a hundred thousand employees and over one hundred offices around the world. These Googlers build products that help create opportunities for everyone, whether down the street or across the globe. So whether you want to be a part of developing…",
    "logo": "https://media.glassdoor.com/sql/9079/google-squarelogo-1441130773284.png"
  },
  "interview_count": 26987,
  "question_count": 26910,
  "average_difficulty": 3.36,
  "experience_counts": {
    "positive": 16810,
    "negative": 3282,
    "neutral": 6251
  },
  "source_counts": {
    "recruiter": 3473,
    "other": 409,
    "employee_referral": 3297,
    "college": 1358,
    "in_person": 273,
    "applied_online": 8841,
    "staffing_agency": 255
  },
  "newest_interview_date": "2026-12-15T05:19:09.163",
  "interviews": [
    {
      "interview_id": "95234532",
      "job_title": "Account Strategist",
      "location": "Dublin, Dublin",
      "date": "2025-02-21T15:14:55.05",
      "interview_date": "2025-02-01T00:00:00",
      "experience": "positive",
      "difficulty": "very difficult",
      "outcome": "no offer",
      "source": "applied online",
      "duration_days": 28,
      "process": "$a6",
      "questions": [
        "Imagine a situation where you didn’t meet your sales targets. What steps would you take to improve and succeed? (RRK)",
        "Imagine you have a client who’s experimenting with a new social media platform, and they’ve shifted 10% from Google Ads to that Social Media. How would you react and tackle this situation? Follow-up: What if those 10% are because the new platform gives better ROI? (RRK)",
        "What was the most ambitious campaign you developed in your past experience, what was its outcome and did it have any incremental investment? (RRK)",
        "You may be pulled into different directions with projects and different timelines. How do you navigate them and how do you prioritize taking into account things that can change at the last minute? (Googleyness)",
        "Imagine your boss assigns a project with a 1 month deadline, and at the last week they make you hand it to a colleague. How do you react and how do you manage it? (Googleyness)"
      ],
      "helpful_count": 87,
      "featured": false
    },
    {
      "interview_id": "106264056",
      "job_title": "Software Engineer",
      "location": "San Jose, CA",
      "date": "2026-11-09T23:12:30.713",
      "interview_date": "2026-10-01T00:00:00",
      "experience": "positive",
      "difficulty": "average",
      "outcome": "no offer",
      "source": "employee referral",
      "duration_days": 14,
      "process": "Two virtual coding interviews, 45 minutes each. The first interviewer skipped the introduction, went straight into the question, and was very relaxed and friendly, so it felt more like a conversation. The second interviewer was more formal and professional. He asked for my introduction, then went deep on my background and projects, including what inspired each one and what real-world use cases it…",
      "questions": [
        "Given a parsed chat log where each message has a username and a word count, return the top N users with the highest total word count, in descending order.",
        "Given a graph as an adjacency list that represents a single ring, return all the nodes in the order they appear on the ring, starting from any node and going in either direction."
      ],
      "helpful_count": 0,
      "featured": false
    },
    {
      "interview_id": "106521234",
      "job_title": "Technical Program Manager",
      "location": "United States",
      "date": "2026-12-04T00:02:18.643",
      "interview_date": null,
      "experience": "neutral",
      "difficulty": "difficult",
      "outcome": "no offer",
      "source": "employee referral",
      "duration_days": 30,
      "process": "The process started with an initial HR screening, followed by a technical judgment interview. After that, I was invited to four additional interviews covering different competencies. The questions included behavioral and hypothetical problem-solving scenarios",
      "questions": [
        "background and pervious project related to your resume."
      ],
      "helpful_count": 0,
      "featured": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Glassdoor Company Interviews",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/glassdoor/companies/interviews" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
- [Crunchbase Organization Details](../../jobs-b2b/crunchbase-organization-details/) (https://dataguru.cc/apis/crunchbase-organization-details/)
