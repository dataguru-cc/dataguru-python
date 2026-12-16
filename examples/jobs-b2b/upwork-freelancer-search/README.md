# Upwork Freelancer Search API: Python example

Search Upwork freelancers by skill or keyword and get matching talent with names, titles, hourly rates, Job Success Scores, badges, earnings, locations, skills and profile links.

A working Python example for the DataGuru **Upwork Freelancer Search API**, a Upwork scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/upwork-freelancer-search/
- Documentation: https://dataguru.cc/documentation/upwork-freelancer-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/upwork/freelancers/search`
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
| `limit` | integer | no | Maximum number of freelancers to return (up to 50). Default: `10`. |
| `query` | string | yes | Skill, job title or keywords, e.g. "react developer" |

## Response

Top-level fields: `query`, `search_url`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "react developer",
  "search_url": "https://www.upwork.com/nx/search/talent/?q=react%20developer",
  "total_results": 10000,
  "returned_results": 10,
  "results": [
    {
      "freelancer_id": "~017036bdae73929f68",
      "name": "Anton C.",
      "title": "React Developer Full Stack Developer Front End Developer AI Next.js",
      "url": "https://www.upwork.com/freelancers/antonchuvirau",
      "description": "👋 Hi! My name is Anton. I'm a React Developer, AI Developer specializing in SaaS, AI-powered web applications, and B2B platforms. I have 6+ years of experience delivering 300+ projects for SaaS, AI, and B2B clients. My work also spans Full Stack Developer React Node and Front End Developer work — production-ready code, built for founders shipping SaaS, AI, and B2B products, with a React Developer…",
      "location": {
        "city": "Barcelona",
        "state": "CT",
        "country": "Spain",
        "country_code": null,
        "timezone": "UTC+02:00 Paris, Madrid",
        "display": "Barcelona, Spain"
      },
      "hourly_rate": 35.0,
      "currency": "USD",
      "job_success_score": 95,
      "badge": "Top Rated Plus",
      "total_earnings": 484762.97,
      "total_hours": 5311.2,
      "total_jobs": 82,
      "skills": [
        "CSS",
        "Front-End Development",
        "JavaScript",
        "React",
        "Redux"
      ],
      "portfolio_items": 62,
      "offers_consultations": true,
      "id_verified": true,
      "agency": {
        "name": "UI UX design AI agency with Full Stack development expertise",
        "url": "https://www.upwork.com/agencies/~01ccd29897a8417a59",
        "logo": "https://assets.static-upwork.com/org-logo/1866877082277417651"
      },
      "photo": "https://www.upwork.com/profile-portraits/c1JWZUlYsYGo510411iBeZ2fkvvvnPX9ODDumBL4kN0F6y88edlt74CvhdkXFtAe14",
      "position": 1
    },
    {
      "freelancer_id": "~01d426ea7e1bbb0876",
      "name": "Amaltas S.",
      "title": "Fullstack React Developer | React Developer, Next.js, AI SaaS, Node.js",
      "url": "https://www.upwork.com/freelancers/~01d426ea7e1bbb0876",
      "description": "I build high-quality web applications, SaaS platforms, and AI-powered products that help businesses launch, modernize, and scale.\n\nI am a Top Rated Plus Upwork freelancer with 10+ years of software development experience, 6,000+ hours delivered, a 100% Job Success Score, and $100K+ in Upwork earnings.\n\nMy core strength is React and Next.js development, backed by full-stack experience across…",
      "location": {
        "city": "Mohali",
        "state": "PUNJAB",
        "country": "India",
        "country_code": null,
        "timezone": "UTC+05:30 Mumbai, Kolkata, Chennai, New Delhi",
        "display": "Mohali, India"
      },
      "hourly_rate": 20.0,
      "currency": "USD",
      "job_success_score": 100,
      "badge": "Top Rated Plus",
      "total_earnings": 126166.56,
      "total_hours": 7462.0,
      "total_jobs": 12,
      "skills": [
        "CSS",
        "Front-End Development",
        "JavaScript",
        "React",
        "Redux"
      ],
      "portfolio_items": 9,
      "offers_consultations": true,
      "id_verified": true,
      "agency": {
        "name": "Talentegia Technologies Pvt. Ltd.",
        "url": "https://www.upwork.com/agencies/~01559cda955b6ac18a",
        "logo": "https://assets.static-upwork.com/org-logo/425249375254638592"
      },
      "photo": "https://www.upwork.com/profile-portraits/c1JY4JHRrPYei5Ui0yFSzHxEZqnesIbBRhXeS0Y1I-LXyHK5F1OH4XyZkfxl74bGS9",
      "position": 4
    },
    {
      "freelancer_id": "~01e631c0abf38bdab9",
      "name": "Vladislav S.",
      "title": "React Developer | Full Stack Developer React Node & Frontend React",
      "url": "https://www.upwork.com/freelancers/~01e631c0abf38bdab9",
      "description": "🔥 Driving Real Results with React & Full Stack Development 🔥\n\n🏆 10+ years of experience\n🚀 60+ completed projects\n💸 $10M+ generated for clients\n⭐ Apps with 24,000+ active users\n\nI’m a Senior Full Stack React Developer with 10+ years of experience building scalable web applications. As a React / Next.js / Node.js develoepr I’ve delivered 60+ projects across SaaS, marketplaces, healthcare, fintech…",
      "location": {
        "city": "Zaporizhzhya",
        "state": "ZAPORIZHIA OBLAST",
        "country": "Ukraine",
        "country_code": null,
        "timezone": "UTC+02:00 Athens, Helsinki, Istanbul",
        "display": "Zaporizhzhya, Ukraine"
      },
      "hourly_rate": 25.0,
      "currency": "USD",
      "job_success_score": 100,
      "badge": "Top Rated Plus",
      "total_earnings": 223340.56,
      "total_hours": 8708.0,
      "total_jobs": 43,
      "skills": [
        "Front-End Development",
        "JavaScript",
        "React",
        "TypeScript",
        "Node.js"
      ],
      "portfolio_items": 12,
      "offers_consultations": false,
      "id_verified": true,
      "agency": {
        "name": "Golden Team Soft",
        "url": "https://www.upwork.com/agencies/~012634613a83fd22a6",
        "logo": "https://assets.static-upwork.com/org-logo/425230276252471296"
      },
      "photo": "https://www.upwork.com/profile-portraits/c1sKybQ5Bm4Q0qpKrXntLDiXLNQK1DhwtfhWytwVgU-F8XePBzczAXRS47rEVQgNbG",
      "position": 5
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Upwork Freelancer Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/upwork/freelancers/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "react developer"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
