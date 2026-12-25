# PitchBook Profile Details API: Python example

Get a company, investor or fund profile from its PitchBook profile URL, including description, quick facts, website, headquarters, industries and verticals, funding rounds, investors, investments and acquisitions, exits, competitors, subsidiaries, patents, related news and FAQs.

A working Python example for the DataGuru **PitchBook Profile Details API**, a PitchBook scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pitchbook-profile-details/
- Documentation: https://dataguru.cc/documentation/pitchbook-profile-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/profiles/details`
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
| `profile_url` | string | yes | Full PitchBook profile URL (e.g. https://pitchbook.com/profiles/company/54782-29). |

## Response

Top-level fields: `url`, `pitchbook_id`, `profile_kind`, `name`, `logo`, `description`, `overview`, `website`, `social_links`, `verticals`, `corporate_office`, `phone`, `address`, `general_information`, `funding_rounds`, `competitors`, `investors`, `investments`, `affiliates`, `patents`, `exits`, `funds`, `co_investors`, `benchmark`, `related_news`, `related_research`, `faqs`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://pitchbook.com/profiles/company/54782-29",
  "pitchbook_id": "54782-29",
  "profile_kind": "company",
  "name": "Stripe",
  "logo": "https://image.pitchbook.com/myiyrcWQFQ4FmsDfgLyHzNw9QYK1769706917290_200x200",
  "description": "Developer of an online financial infrastructure platform designed to accept payments, grow revenue, and accelerate new business opportunities. The company offers a developer-centric, API-driven payments platform that simplifies payment infrastructure complexity and provides a suite of ancillary commerce enablement and financial services products, enabling companies to accept payments, send…",
  "overview": {
    "year_founded": "2010",
    "status": "Private",
    "employees": "10,000",
    "latest_deal_type": "Debt",
    "latest_deal_amount": "$418K",
    "investors": "166"
  },
  "website": "http://www.stripe.com",
  "social_links": {
    "linkedin": "https://www.linkedin.com/company/stripe",
    "x": "https://twitter.com/stripe",
    "facebook": "https://www.facebook.com/StripeHQ"
  },
  "verticals": [
    "SaaS",
    "Artificial Intelligence & Machine Learning",
    "FinTech",
    "Mobile"
  ],
  "corporate_office": [
    "354 Oyster Point Boulevard",
    "South San Francisco, CA 94080",
    "United States"
  ],
  "phone": null,
  "address": {
    "street": "354 Oyster Point Boulevard",
    "city": "South San Francisco",
    "region": "California",
    "postal_code": "94080",
    "country": "United States"
  },
  "general_information": {
    "formerly_known_as": "DevPayments, HGSC, SlashDevSlashFinance",
    "ownership_status": "Privately Held (backing)",
    "financing_status": "Venture Capital-Backed",
    "primary_industry": "Other Financial Services",
    "other_industries": "Financial Software"
  },
  "funding_rounds": {
    "total": 10,
    "items": [
      {
        "deal_type": "30. Debt - General",
        "date": null,
        "amount": "$418K",
        "raised_to_date": null,
        "post_val": null,
        "status": "Completed",
        "stage": "Profitable",
        "profile_url": null
      },
      {
        "deal_type": "22. Later Stage VC",
        "date": "08-Jan-2024",
        "amount": null,
        "raised_to_date": "$9.7B",
        "post_val": null,
        "status": "Completed",
        "stage": "Generating Revenue",
        "profile_url": null
      }
    ]
  },
  "competitors": {
    "total": 120,
    "items": [
      {
        "company_name": "Payscout",
        "financing_status": "Venture Capital-Backed",
        "location": "Sherman Oaks, CA",
        "employees": null,
        "total_raised": null,
        "last_financing_date_type": null,
        "last_financing_amount": null,
        "profile_url": "https://pitchbook.com/profiles/company/96534-82"
      },
      {
        "company_name": "Matchmove",
        "financing_status": "Venture Capital-Backed",
        "location": "Singapore, Singapore",
        "employees": null,
        "total_raised": null,
        "last_financing_date_type": null,
        "last_financing_amount": null,
        "profile_url": "https://pitchbook.com/profiles/company/89601-85"
      }
    ]
  },
  "patents": {
    "total": 5,
    "items": [
      {
        "publication_id": "US-12725150-B1",
        "patent_title": "Systems and methods for controlling execution of operations across services distributed in networked environments via network operation protocols",
        "status": "Active",
        "first_filing_date": "10-Dec-2025",
        "technology_cpc": null,
        "citations": null,
        "profile_url": null
      },
      {
        "publication_id": "US-20260300467-A1",
        "patent_title": "Systems and methods for configuration of execution of authorization processes for access to a distributed service system",
        "status": "Pending",
        "first_filing_date": "31-Mar-2025",
        "technology_cpc": "G06F21/44",
        "citations": null,
        "profile_url": null
      }
    ]
  },
  "investors": {
    "total": 166,
    "items": [
      {
        "investor_name": "Irving Investors",
        "investor_type": "Growth/Expansion",
        "holding": "Minority",
        "investor_since": null,
        "participating_rounds": null,
        "profile_url": null
      },
      {
        "investor_name": "Robinhood Ventures (Menlo Park)",
        "investor_type": "Venture Capital",
        "holding": "Minority",
        "investor_since": null,
        "participating_rounds": null,
        "profile_url": null
      }
    ]
  },
  "investments": {
    "total": 137,
    "items": [
      {
        "company_name": "ArchAstro",
        "deal_date": "30-Nov-2026",
        "deal_type": "Merger/Acquisition",
        "deal_size": null,
        "industry": "Business/Productivity Software",
        "lead_partner": null,
        "profile_url": "https://pitchbook.com/profiles/company/1505162-08"
      },
      {
        "company_name": "OpenRouter",
        "deal_date": "10-Nov-2026",
        "deal_type": "Merger/Acquisition",
        "deal_size": null,
        "industry": "Business/Productivity Software",
        "lead_partner": null,
        "profile_url": "https://pitchbook.com/profiles/company/593134-93"
      }
    ]
  },
  "affiliates": {
    "total": 20,
    "items": [
      {
        "name": "ArchAstro",
        "industry": null,
        "location": "Seattle, WA",
        "year_founded": "2026",
        "profile_url": "https://pitchbook.com/profiles/company/1505162-08"
      },
      {
        "name": "OpenRouter",
        "industry": null,
        "location": "New York, NY",
        "year_founded": "2023",
        "profile_url": "https://pitchbook.com/profiles/company/593134-93"
      }
    ]
  },
  "related_news": [
    {
      "title": "Stripe’s $7B+ OpenRouter deal signals shift to AI plumbing",
      "summary": "With its latest AI acquisition, Stripe is proving the fintech AI playbook is all about owning the infrastructure stack.",
      "date": "Aug 19, 2026",
      "url": "https://pitchbook.com/news/articles/stripes-openrouter-deal-shift-to-ai-plumbing",
      "image": "https://pitchbook.brightspotcdn.com/52/45/bf6a20254db08fb6318674915994/gettyimages-1322377127.jpg"
    },
    {
      "title": "Stripe and Advent's bid for PayPal is not irresistible",
      "summary": "The bid values the business at 7x EBITDA, less than has been paid for weaker payments businesses.",
      "date": "Jul 15, 2026",
      "url": "https://pitchbook.com/news/articles/stripe-and-advents-bid-for-paypal-is-not-irresistible",
      "image": "https://pitchbook.brightspotcdn.com/aa/77/29d94a3640cd935f0949763e4411/gettyimages-2262985909.jpg"
    },
    {
      "title": "The world's most valuable VC-backed companies",
      "summary": "The PitchBook 100 is a ranking of the highest-valued venture-capital-backed companies along with recent secondary pricing data",
      "date": "Oct 2, 2026",
      "url": "https://pitchbook.com/news/articles/pitchbook-100-most-valuable-vc-backed-startup-companies",
      "image": "https://pitchbook.brightspotcdn.com/6d/d3/45ba2ea44a78ad4900e1d24a9dd1/data-tools-vcunicorns-euro-header-image.png"
    }
  ],
  "related_research": [
    {
      "title": "AI Report: Fundraising Surpasses $500 Billion in 2026, a New Record",
      "date": "November 4, 2026",
      "url": "https://pitchbook.com/news/reports/q3-2026-ai-report-fundraising-surpasses-500-billion-in-2026-a-new-record"
    },
    {
      "title": "Fintech Report: A Selective Investment Environment Favoring AI-Native Bets",
      "date": "October 22, 2026",
      "url": "https://pitchbook.com/news/reports/q3-2026-fintech-report-a-selective-investment-environment-favoring-ai-native-bets"
    },
    {
      "title": "Enterprise SaaS Report: VC Funding Rebounds Beneath Quarter's Headline Decline",
      "date": "August 3, 2026",
      "url": "https://pitchbook.com/news/reports/q2-2026-enterprise-saas-report-vc-funding-rebounds-beneath-quarters-headline-decline"
    }
  ],
  "faqs": [
    {
      "question": "When was Stripe founded?",
      "answer": "Stripe was founded in 2010."
    },
    {
      "question": "Where is Stripe headquartered?",
      "answer": "Stripe is headquartered in South San Francisco, CA."
    },
    {
      "question": "What is the size of Stripe?",
      "answer": "Stripe has 10,000 total employees."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook Profile Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/profiles/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://pitchbook.com/profiles/company/54782-29"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
