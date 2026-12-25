# TrustRadius Software Details API: Python example

Get a software product's TrustRadius profile and reviews from its URL, including score, rating and review counts, star distribution, vendor, categories, review insights with pros and cons, reviewer breakdowns, installations by industry and a page of reviews with reviewer details.

A working Python example for the DataGuru **TrustRadius Software Details API**, a TrustRadius scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/trustradius-software-details/
- Documentation: https://dataguru.cc/documentation/trustradius-software-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/trustradius/software/details`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `page` | integer | no | Reviews page (10 reviews per page). Default: `1`. |
| `product_url` | string | yes | Full TrustRadius product URL (e.g. https://www.trustradius.com/products/hubspot-crm/reviews). |

## Response

Top-level fields: `product_id`, `name`, `slug`, `url`, `homepage`, `logo`, `vendor`, `categories`, `score`, `score_scale`, `ratings_count`, `review_count`, `star_distribution`, `review_insights`, `reviewer_company_sizes`, `reviewer_roles`, `reviewer_countries`, `installations`, `page`, `total_pages`, `reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_id": "552826bca2f0781500fa6c87",
  "name": "HubSpot CRM",
  "slug": "hubspot-crm",
  "url": "https://www.trustradius.com/products/hubspot-crm/reviews",
  "homepage": "https://www.hubspot.com/products/crm",
  "logo": "https://media.trustradius.com/product-logos/kG/MD/54OQMXSHX37V-180x180.PNG",
  "vendor": {
    "id": "5061d92eec3bbf02000000cb",
    "name": "HubSpot",
    "homepage": "https://www.hubspot.com",
    "logo": "https://media.trustradius.com/vendor-logos/ZJ/Zr/DR3HTSJJBX3N-180x180.PNG"
  },
  "categories": [
    {
      "name": "Customer Relationship Management (CRM)",
      "url": "https://www.trustradius.com/categories/crm"
    }
  ],
  "score": 8.5,
  "score_scale": 10,
  "ratings_count": 5576,
  "review_count": 1770,
  "star_distribution": {
    "5": 1219,
    "4": 491,
    "3": 43,
    "2": 10,
    "1": 7
  },
  "review_insights": {
    "title": "Insights from HubSpot CRM Reviewers",
    "based_on": "Based on 66 verified reviews published in the last 18 months",
    "summary": "HubSpot CRM is primarily utilized by organizations to manage and track customer interactions, leads, and sales processes, addressing business problems related to scattered information and inefficient workflows. It serves as a central hub for customer and lead data, fostering collaboration across sales, marketing, and support teams. In TrustRadius reviews, its robust capabilities for contact and…",
    "pros": [
      "Seamless integrations with various external applications",
      "Robust contact and customer data management",
      "Effective workflow automation for tasks and email sequences",
      "Significant time savings through process streamlining",
      "Simple and visual pipeline and deal management"
    ],
    "cons": [
      "High pricing model, particularly for advanced features and upgrades",
      "Limited flexibility and customization in reporting and analytics",
      "Clunky or limited integrations with specific third-party tools",
      "Platform navigation and overall complexity can be challenging",
      "Desire for more flexible and native automation options"
    ]
  },
  "reviewer_company_sizes": [
    {
      "value": "small",
      "count": 951
    },
    {
      "value": "medium",
      "count": 741
    },
    {
      "value": "large",
      "count": 78
    }
  ],
  "reviewer_roles": [
    {
      "value": "User",
      "count": 1736
    },
    {
      "value": "Support",
      "count": 559
    },
    {
      "value": "Manager",
      "count": 436
    }
  ],
  "reviewer_countries": [
    {
      "value": "USA",
      "count": 933
    },
    {
      "value": "CAN",
      "count": 158
    },
    {
      "value": "IND",
      "count": 110
    }
  ],
  "installations": {
    "total": 52985,
    "updated": "2026-12-15T12:41:23.372Z",
    "by_industry": [
      {
        "industry": "Professional, Scientific, and Technical Services",
        "naics_code": "54",
        "companies": 11290,
        "share_percent": 21.3
      },
      {
        "industry": "Information",
        "naics_code": "51",
        "companies": 6503,
        "share_percent": 12.3
      }
    ]
  },
  "page": 1,
  "total_pages": 177,
  "reviews": [
    {
      "id": "hubspot-crm-2026-12-02-13-09-31-306",
      "url": "https://www.trustradius.com/reviews/hubspot-crm-2026-12-02-13-09-31-306",
      "title": "HubSpot CRM - good and also needs work",
      "rating": 8.0,
      "date": "2026-12-14T18:57:43.398Z",
      "source": "Incentivized",
      "verification": "Vetted Review",
      "use_cases": "We use HubSpot CRM to organize our clients, their needs, our outreach & communication, as well as our marketing planning/campaigns. The product addresses the fact that we previously had at least 5-10 platforms to go to & through in order to get a complete picture of our clients, their needs, their current products, our marketing initiatives, etc.",
      "pros": [
        "Marketing Studio gives a full, actionable, trackable view of marketing campaigns",
        "Segmentation/lists & workflows help us to automate the things we know are coming so that we can focus on the day-to-day",
        "Breeze/their AI assistant is helpful for new team members, as well as on-the-fly questions around the screen you're on & the best practices for actions we could take.",
        "Agents are easy to build & deploy",
        "My support team has always been easy to connect with and helpful in finding answers."
      ],
      "cons": [
        "Agents are great but the credit model Definitely needs work",
        "Breeze is very helpful but can also tell you it \"can do\" things it can't do",
        "I sign up for a Lot of their Betas, which are amazing but also, it sometimes feels like departments are building too separate from one another to give a cohesive feel across the platform"
      ],
      "likelihood_to_recommend": "I think HubSpot CRM is well suited for a business willing to put in some time upfront to learn ALL that they have to offer. It's a lot but it's worth it for the right company looking to do all things from one platform with a well-built AI assistant built in. It offers a good amount of customization opportunity. That can also be a detriment to those looking to just plug & play, as folks can get…",
      "other_answers": {},
      "reviewer": {
        "name": "Tracy Siri",
        "job_title": "CMO+",
        "job_type": "C-Level Executive",
        "department": "Finance and Accounting",
        "company": "concierge wealth management",
        "company_size": "1-10 employees",
        "industry": null,
        "headline": "CMO+ in Finance and Accounting at concierge wealth management (1-10 employees)",
        "years_experience": 5,
        "profile_url": "https://www.trustradius.com/users/6b106c7d6f61c3dac4b5944a"
      }
    },
    {
      "id": "hubspot-crm-2026-11-17-14-45-43-538",
      "url": "https://www.trustradius.com/reviews/hubspot-crm-2026-11-17-14-45-43-538",
      "title": "Best in class",
      "rating": 10.0,
      "date": "2026-12-08T18:29:12.815Z",
      "source": "Incentivized",
      "verification": "Vetted Review",
      "use_cases": "I work in Marketing and use HubSpot CRM as the backbone of our Marketing operations. We use the HubSpot CRM to track both customers and prospects down the funnel, build targeted lists, see touchpoint activity to understand what marketing activities are making an impact etc.",
      "pros": [
        "User friendly interfact",
        "Centralized tracking so Marketing & Sales work on the same data",
        "Integrated with our other tools"
      ],
      "cons": [
        "Nothing major - it's best in class",
        "Sometimes it's tricky to build the reports I want to see, but I use the Hubspot MCP with Claude and view it there",
        "Mismatch between contact & company properties"
      ],
      "likelihood_to_recommend": "I think it's well suited to all enterprise teams and wouldn't point out any specific scenarios to not use it.",
      "other_answers": {},
      "reviewer": {
        "name": "Roxy Kaye",
        "job_title": "Director of Integrated Marketing",
        "job_type": "Employee",
        "department": "Marketing",
        "company": "Agora",
        "company_size": "51-200 employees",
        "industry": null,
        "headline": "Director of Integrated Marketing in Marketing at Agora (51-200 employees)",
        "years_experience": 5,
        "profile_url": "https://www.trustradius.com/users/6afaeea718be3ab85ee7d71d"
      }
    },
    {
      "id": "hubspot-crm-2026-11-05-09-14-34-107",
      "url": "https://www.trustradius.com/reviews/hubspot-crm-2026-11-05-09-14-34-107",
      "title": "HubSpot CRM Overview",
      "rating": 8.0,
      "date": "2026-11-09T18:53:00.990Z",
      "source": "Incentivized",
      "verification": "Vetted Review",
      "use_cases": "We mostly used HubSpot CRM as an email automation tool for customer specific campaigns. We used it because of it's analytics and it proposed 'high deliverability' usecase. It also had feedback or form (cannot specifically recall) option and that was very useful for getting customer NPS survey campaigns as it allowed our customers to select the number inside the campaign itself.",
      "pros": [
        "Email Analytics (geography, digital footprints, age)",
        "Email Automation",
        "Easy form and Survey building capabilities"
      ],
      "cons": [
        "Inbuilt email/domain warmup setting",
        "Enhanced Email activity based CRM",
        "Email sentiment analysis (AI-feature)"
      ],
      "likelihood_to_recommend": "I don't want to compare, but have to say, HubSpot CRM looks like Salesforce's younger brother, who dresses well (the UI is polished) and tries to be like his elder brother(UX and Capabilites of SFDC are unmatched).\nThen again, both are two different CRMs and that's just what I think. Salesforce is for when you're unable to handle the pace at which you're scaling whereas HubSpot CRM is for an…",
      "other_answers": {},
      "reviewer": {
        "name": "Anshul Kumar",
        "job_title": "Senior Analyst - ABM Outbound",
        "job_type": "Strategist",
        "department": "Marketing",
        "company": "HighRadius",
        "company_size": "1001-5000 employees",
        "industry": null,
        "headline": "Senior Analyst - ABM Outbound in Marketing at HighRadius (1001-5000 employees)",
        "years_experience": 2,
        "profile_url": "https://www.trustradius.com/users/6ae094cf8bf3dab4bd2a94d7"
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TrustRadius Software Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trustradius/software/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.trustradius.com/products/hubspot-crm/reviews"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
