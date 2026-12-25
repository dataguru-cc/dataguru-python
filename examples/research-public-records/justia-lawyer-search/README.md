# Justia Lawyer Search API: Python example

Search Justia's US lawyer directory by state, city and practice area and get up to 40 lawyers per page with firms, phone numbers, addresses, ratings, experience, practice areas and law schools.

A working Python example for the DataGuru **Justia Lawyer Search API**, a Justia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/justia-lawyer-search/
- Documentation: https://dataguru.cc/documentation/justia-lawyer-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/justia/lawyers/search`
- Price: $0.0036 per successful request ($3.60 per 1,000). New accounts get $1.00 of free credit.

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
| `city` | string | no | City within the state, e.g. "Los Angeles". Leave empty for the whole state. |
| `limit` | integer | no | Maximum number of lawyers to return from the page (1-40). Default: `40`. |
| `page` | integer | no | Directory page number (40 lawyers per page). Default: `1`. |
| `practice_area` | string | no | Practice area, e.g. "Criminal Law", "Personal Injury", "Immigration Law" or "DUI & DWI". Leave empty for all lawyers. |
| `state` | string | yes | US state as a two-letter code or full name, e.g. "CA" or "New York". |

## Response

Top-level fields: `search_url`, `page_title`, `filters`, `page`, `has_next_page`, `returned_results`, `results`, `featured`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_url": "https://www.justia.com/lawyers/personal-injury/california/los-angeles",
  "page_title": "Best Personal Injury Lawyers in Los Angeles, CA",
  "filters": {
    "state": "california",
    "city": "los-angeles",
    "practice_area": "personal-injury"
  },
  "page": 1,
  "has_next_page": true,
  "returned_results": 40,
  "results": [
    {
      "profile_id": 65163,
      "name": "Steven M. Sweat",
      "profile_url": "https://lawyers.justia.com/lawyer/steven-m-sweat-65163",
      "photo_url": "https://justatic.com/profile-images/65163-1712092424-sl.jpeg",
      "firm": "Steven M. Sweat, Personal Injury Lawyers, APC",
      "phone": "+1 555-0100",
      "address": {
        "street": "11500 W Olympic Blvd, #488",
        "city": "Los Angeles",
        "region": "CA",
        "postal_code": "90064",
        "country": null
      },
      "latitude": 34.0367902,
      "longitude": -118.4431785,
      "years_experience": 30,
      "summary": "Los Angeles, CA Personal Injury Attorney with 30 years of experience",
      "practice_areas": [
        "Personal Injury",
        "Employment",
        "Insurance Claims",
        "Products Liability"
      ],
      "law_schools": [
        "California Western School of Law",
        "Florida State University - Panama City campus"
      ],
      "free_consultation": true,
      "claimed_profile": true,
      "badges": [
        "Claimed Lawyer Profile",
        "Offers Video Conferencing",
        "Q&A",
        "LII Gold",
        "Social Media"
      ],
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": 4
    },
    {
      "profile_id": 98565,
      "name": "Juan J. Dominguez",
      "profile_url": "https://lawyers.justia.com/lawyer/juan-j-dominguez-98565",
      "photo_url": "https://justatic.com/profile-images/98565-1574204430-sl.jpg",
      "firm": "The Dominguez Firm, LLP",
      "phone": "+1 555-0100",
      "address": {
        "street": "3250 Wilshire Blvd, Suite 2200",
        "city": "Los Angeles",
        "region": "CA",
        "postal_code": "90010",
        "country": null
      },
      "latitude": 34.061086,
      "longitude": -118.2933151,
      "years_experience": 39,
      "summary": "Los Angeles, CA Personal Injury Attorney with 39 years of experience",
      "practice_areas": [
        "Personal Injury",
        "Employment",
        "Products Liability",
        "Workers' Comp"
      ],
      "law_schools": [
        "University of California Law San Francisco"
      ],
      "free_consultation": true,
      "claimed_profile": true,
      "badges": [
        "Claimed Lawyer Profile",
        "Offers Video Conferencing",
        "Q&A",
        "Social Media"
      ],
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": 8
    },
    {
      "profile_id": 1494612,
      "name": "Bobby Shamuilian",
      "profile_url": "https://lawyers.justia.com/lawyer/bobby-shamuilian-1494612",
      "photo_url": "https://justatic.com/profile-images/1494612-1785079881-sl.jpeg",
      "firm": "Los Angeles Criminal Defense Attorney at Law Bobby Shamuilian",
      "phone": "+1 555-0100",
      "address": {
        "street": "527 W 7th St #936",
        "city": "Los Angeles",
        "region": "CA",
        "postal_code": "90014",
        "country": null
      },
      "latitude": 34.0472327,
      "longitude": -118.2561416,
      "years_experience": 14,
      "summary": "Los Angeles, CA Personal Injury Lawyer with 14 years of experience",
      "practice_areas": [
        "Personal Injury",
        "Criminal",
        "DUI",
        "Domestic Violence"
      ],
      "law_schools": [
        "University of La Verne College of Law"
      ],
      "free_consultation": true,
      "claimed_profile": true,
      "badges": [
        "Claimed Lawyer Profile",
        "Offers Video Conferencing",
        "Social Media",
        "Responsive Law"
      ],
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": 2
    }
  ],
  "featured": [
    {
      "profile_id": 1523932,
      "name": "Scott A Ritsema",
      "profile_url": "https://lawyers.justia.com/lawyer/scott-a-ritsema-1523932",
      "photo_url": "https://justatic.com/profile-images/1523932-1763659743-s.jpeg",
      "phone": "+1 555-0100",
      "serving": "Personal Injury Lawyer Serving Los Angeles, CA",
      "tagline": "Experienced Personal Injury attorney, ready to fight for you!",
      "description": "I am a skilled and knowledgeable personal injury attorney, committed to helping those in the LA area. I will help you through every step of your case. Call or visit my website for more information.",
      "website": "https://www.justia.lawyer/1523932/ca-los-angeles-personal-injury.html?utm_source=justia&utm_medium=justia-lawyer-directory&utm_campaign=platinum-personal-injury-los-angeles-long-beach-glendale-ca",
      "free_consultation": true,
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": null
    },
    {
      "profile_id": 1756592,
      "name": "Rudolf Petrosyan",
      "profile_url": "https://lawyers.justia.com/lawyer/rudolf-petrosyan-1756592",
      "photo_url": "https://justatic.com/profile-images/1756592-1797019969-s.png",
      "phone": "+1 555-0100",
      "serving": "Personal Injury Lawyer Serving Los Angeles, CA",
      "tagline": "Aggressive, effective personal injury representation. Free consultation!",
      "description": "I am dedicated to representing accident and injury victims. I aggressively challenge insurance companies to get the maximum compensation owed to my clients. Let me advocate on your behalf. Call for a free consultation!",
      "website": "https://lorplaw.com/?utm_source=justia&utm_medium=justia-lawyer-directory&utm_campaign=gold-personal-injury-los-angeles-long-beach-glendale-ca",
      "free_consultation": true,
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": null
    },
    {
      "profile_id": 1483668,
      "name": "Ben Yeroushalmi",
      "profile_url": "https://lawyers.justia.com/lawyer/ben-yeroushalmi-1483668",
      "photo_url": "https://justatic.com/profile-images/1483668-1562708372-s.jpg",
      "phone": "+1 555-0100",
      "serving": "Personal Injury Lawyer Serving Los Angeles, CA",
      "tagline": "Free Consultation! Aggressive Representation for Personal Injury! Get Help Now!",
      "description": "I have extensive experience and success representing victims of personal injury. I passionately advocate for those harmed by the negligence of others! Visit my website to see testimonials. Call for a free consultation.",
      "website": "http://www.yeroushalmilaw.com/ben-yeroushalmi.html",
      "free_consultation": true,
      "rating": 10.0,
      "rating_label": "Top Rated Lawyer 10/10",
      "peer_reviews": null
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Justia Lawyer Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/justia/lawyers/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"state": "CA"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
