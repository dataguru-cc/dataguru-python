# Upwork Freelancer Details API: Python example

Get an Upwork freelancer's public profile from its URL, including title, overview, hourly rate, Job Success Score, rating, hours and jobs worked, skills, agencies, portfolio and recent work history with client feedback.

A working Python example for the DataGuru **Upwork Freelancer Details API**, a Upwork scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/upwork-freelancer-details/
- Documentation: https://dataguru.cc/documentation/upwork-freelancer-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/upwork/freelancers/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Upwork Freelancer Search](../../jobs-b2b/upwork-freelancer-search/) to find a `profile_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full Upwork freelancer profile URL (e.g. https://www.upwork.com/freelancers/~017036bdae73929f68). |

## Response

Top-level fields: `freelancer_id`, `url`, `vanity_name`, `name`, `title`, `description`, `location`, `photo`, `video_url`, `hourly_rate`, `currency`, `job_success_score`, `badge`, `rating`, `total_feedback`, `total_hours`, `total_jobs`, `hourly_jobs`, `fixed_price_jobs`, `hire_again_percentage`, `member_since`, `last_worked_on`, `availability`, `id_verified`, `phone_verified`, `open_to_contract_to_hire`, `skills`, `specialized_profiles`, `categories`, `agencies`, `portfolio_total`, `portfolio`, `work_history`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "freelancer_id": "~017036bdae73929f68",
  "url": "https://www.upwork.com/freelancers/antonchuvirau",
  "vanity_name": "antonchuvirau",
  "name": "Anton C.",
  "title": "React Developer Full Stack Developer Front End Developer AI Next.js",
  "description": "👋 Hi! My name is Anton. I'm a React Developer, AI Developer specializing in SaaS, AI-powered web applications, and B2B platforms. I have 6+ years of experience delivering 300+ projects for SaaS, AI, and B2B clients. My work also spans Full Stack Developer React Node and Front End Developer work — production-ready code, built for founders shipping SaaS, AI, and B2B products, with a React Developer…",
  "location": {
    "city": "Barcelona",
    "state": "CT",
    "country": "Spain",
    "country_code": "ES",
    "timezone": "UTC+02:00 Paris, Madrid",
    "display": "Barcelona, Spain"
  },
  "photo": "https://www.upwork.com/profile-portraits/c1JWZUlYsYGo510411iBeZ2fkvvvnPX9ODDumBL4kN0F7_b2ek4oglGuqbXB1fHqfg",
  "video_url": "https://youtu.be/bTEiNovtqV8",
  "hourly_rate": 35,
  "currency": "USD",
  "job_success_score": 95,
  "badge": "Top Rated Plus",
  "rating": 4.86,
  "total_feedback": 62,
  "total_hours": 5311.2,
  "total_jobs": 79,
  "hourly_jobs": 51,
  "fixed_price_jobs": 31,
  "hire_again_percentage": 90,
  "member_since": "2015-11-02T18:13:48Z",
  "last_worked_on": "2026-12-13T00:00:00.000Z",
  "availability": "More than 30 hrs/week",
  "id_verified": true,
  "phone_verified": true,
  "open_to_contract_to_hire": true,
  "skills": [
    "React",
    "Node.js",
    "CSS",
    "Front-End Development",
    "JavaScript"
  ],
  "specialized_profiles": [
    "Front-End Development",
    "Full Stack Development"
  ],
  "categories": [
    {
      "group": "Web, Mobile & Software Dev",
      "categories": [
        "Desktop Application Development",
        "Web & Mobile Design",
        "Ecommerce Development",
        "Web Development",
        "Mobile Development"
      ]
    },
    {
      "group": "IT & Networking",
      "categories": [
        "ERP/CRM Software"
      ]
    },
    {
      "group": "Data Science & Analytics",
      "categories": [
        "AI & Machine Learning"
      ]
    }
  ],
  "agencies": [
    {
      "name": "UI UX design AI agency with Full Stack development expertise",
      "url": "https://www.upwork.com/agencies/~01ccd29897a8417a59",
      "logo": "https://assets.static-upwork.com/org-logo/1866877082277417651",
      "rating": 4.767184951,
      "total_feedback": 59,
      "badge": "Top Rated Plus"
    }
  ],
  "portfolio_total": 62,
  "portfolio": [
    {
      "title": "Full Stack Developer | React Native | AI Developer | SaaS | Next.js",
      "description": "A nightlife startup needed a mobile app for finding events: a home screen with search, filters, and dated event cards. I have worked over 5,000 Upwork hours, and about 70% of my clients hire me again; I built it as a React Developer with TypeScript, Redux, and Node.js. React Native App Developer screens stay smooth, a React Developer Firebase backend handles sign-in, and a React Next JS Developer…",
      "thumbnail": "https://www.upwork.com/att/download/portfolio/persons/uid/661244835734204416/profile/projects/files/fd7708b5-bd12-4263-baec-502d717eabcd",
      "project_url": null,
      "video_url": null,
      "completion_date": null,
      "skills": []
    },
    {
      "title": "Full Stack Developer AI Developer Marketplace React Developer Next.js",
      "description": "A shoe brand needed an online store: a mobile catalog with filters, plus a product page with sizes, colors, and an Add to bag button. In over 6 years, I have shipped over 70 projects; my React Developer build paired Next.js with Responsive Design, Bootstrap, and Web Design for the storefront. Front End Developer React galleries stay crisp; Python Full Stack Developer catalog sync, Full Stack…",
      "thumbnail": "https://www.upwork.com/att/download/portfolio/persons/uid/661244835734204416/profile/projects/files/25e67ae3-2f27-41cb-9191-1322a32fd426",
      "project_url": null,
      "video_url": null,
      "completion_date": null,
      "skills": []
    },
    {
      "title": "Full Stack Developer | React Developer AI | MCP RAG | Next.js Node.js",
      "description": "A grower needed a zone dashboard: irrigation flow, pumps, sensor alerts, and a zones table with climate and soil moisture. My AI coding workflow cuts costs by about 20% and speeds delivery by about 30%; my React Developer work covered Next.js, Node.js, Redux, MongoDB, and Front-End Development. Front End Developer React maps stay live; Full Stack Developer React Node sensor services, Full Stack…",
      "thumbnail": "https://www.upwork.com/att/download/portfolio/persons/uid/661244835734204416/profile/projects/files/19ce1da3-ada9-4b51-815a-bfd261013ad0",
      "project_url": null,
      "video_url": null,
      "completion_date": null,
      "skills": []
    }
  ],
  "work_history": {
    "completed_total": 76,
    "completed": [
      {
        "title": "Front End Developer | React Full Stack Developer | AI React Developer | SaaS",
        "contract_type": "fixed",
        "status": "closed",
        "started_on": "2026-09-24T16:35:08.594Z",
        "ended_on": "2026-09-28T12:21:22.892Z",
        "total_hours": null,
        "description": "We're hiring a Front End Developer for a 1-month project on our growing SaaS platform. Great fit for a React Full Stack Developer or an AI React Developer who enjoys a structured, design-driven workflow rather than ambiguous, open-ended tasks.\n\nHow we work: backend engineers finish their part first, then I design the UI in Figma (using Figma MCP) and create a detailed Front End ticket in Jira…",
        "client_name": null,
        "job_url": null,
        "rating": 5,
        "client_feedback": null,
        "freelancer_response": "It was pleasure to work with you. In case you need a Front End Developer | React Full Stack Developer | AI React Developer | SaaS. Feel free to reach me out",
        "skills": [
          "Vue.js",
          "Responsive Design",
          "React",
          "Node.js",
          "CSS"
        ]
      },
      {
        "title": "React Developer / Full Stack Developer or Front End Developer React for Website development",
        "contract_type": "fixed",
        "status": "closed",
        "started_on": "2026-09-01T18:03:45.484Z",
        "ended_on": "2026-09-18T21:21:58.025Z",
        "total_hours": null,
        "description": "React Developer / Full Stack Developer or Front End Developer React for Website development",
        "client_name": null,
        "job_url": null,
        "rating": 5,
        "client_feedback": null,
        "freelancer_response": "Thank you for 5 stars. I really appreciate! Looking forward to working with you again on new tasks where you need assistance of a React Developer / Full Stack Developer or Front End Developer React",
        "skills": []
      }
    ],
    "in_progress_total": 3,
    "in_progress": [
      {
        "title": "React Full Stack Developer for AI SaaS",
        "contract_type": "hourly",
        "status": "active",
        "started_on": "2026-10-20T16:49:39.510Z",
        "ended_on": null,
        "total_hours": 18,
        "description": "We are looking for an experienced React Developer and Full Stack Developer to join UX MIND\non a long-term, hourly basis. Our focus is AI Next.js SaaS products: modern web platforms\nwith AI-powered features, subscription billing and data-rich dashboards.\nAbout the project\nYou will build and extend a SaaS platform with AI-driven workflows (assistants, insights,\nautomation). The stack is Next.js…",
        "client_name": "Taylor S.",
        "job_url": "https://www.upwork.com/jobs/~022112372101313236203",
        "rating": null,
        "client_feedback": null,
        "freelancer_response": null,
        "skills": [
          "JavaScript",
          "React",
          "HTML5",
          "jQuery",
          "Node.js"
        ]
      },
      {
        "title": "Next.js & React.js Developer for B2B E-commerce MVP",
        "contract_type": "fixed",
        "status": "active",
        "started_on": "2026-07-28T17:04:03.066Z",
        "ended_on": null,
        "total_hours": null,
        "description": "We are building a high-performance B2B marketing and content platform for a make-to-order manufacturing company.\n\nWhile the ordering process is handled externally through a SAAS solution, the website itself must act as a lead-generation and content 'machine'.\n\nProject Scope & Tech Stack:\nWe want to start fast with a focused MVP consisting of the core marketing pages, a component library, and a…",
        "client_name": "Laurent V.",
        "job_url": "https://www.upwork.com/jobs/~022065807488617219571",
        "rating": null,
        "client_feedback": null,
        "freelancer_response": null,
        "skills": [
          "Next.js",
          "Tailwind CSS",
          "API Integration",
          "React",
          "TypeScript"
        ]
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Upwork Freelancer Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/upwork/freelancers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
