# Justia Lawyer Details API: Python example

Get a lawyer's Justia profile, including firm, offices, phone, website, ratings, practice areas, bar admissions, education, experience, awards, associations, languages and fees.

A working Python example for the DataGuru **Justia Lawyer Details API**, a Justia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/justia-lawyer-details/
- Documentation: https://dataguru.cc/documentation/justia-lawyer-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/justia/lawyers/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Justia Lawyer Search](../../research-public-records/justia-lawyer-search/) to find a `profile_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full Justia lawyer profile URL (e.g. https://lawyers.justia.com/lawyer/michael-eric-kraut-154028). |

## Response

Top-level fields: `profile_id`, `name`, `profile_url`, `photo_url`, `listing_tier`, `firm`, `phone`, `website`, `rating`, `rating_label`, `peer_reviews`, `client_reviews`, `years_experience`, `highlights`, `job_titles`, `biography`, `practice_areas`, `jurisdictions`, `offices`, `experience`, `education`, `awards`, `associations`, `languages`, `fees`, `video_conferencing`, `websites`, `social_profiles`, `badges`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "profile_id": 0,
  "name": "string",
  "profile_url": "https://example.com/...",
  "photo_url": "https://example.com/...",
  "listing_tier": "string",
  "firm": "string",
  "phone": "string",
  "website": "string",
  "rating": 0.0,
  "rating_label": "string",
  "peer_reviews": 0,
  "client_reviews": 0,
  "years_experience": 0,
  "highlights": [
    "string"
  ],
  "job_titles": [
    "string"
  ],
  "biography": "string",
  "practice_areas": [
    {
      "name": "string",
      "sub_areas": [
        "string"
      ]
    }
  ],
  "jurisdictions": [
    {
      "jurisdiction": "string",
      "admitted_by": "string",
      "bar_number": "string",
      "admitted_since": 0
    }
  ],
  "offices": [
    {
      "name": "string",
      "note": "string",
      "street": "string",
      "city": "string",
      "region": "string",
      "postal_code": "string",
      "phone": "string",
      "latitude": 0.0,
      "longitude": 0.0,
      "hours": [
        {
          "day": "string",
          "hours": "string"
        }
      ]
    }
  ],
  "experience": [
    {
      "title": "string",
      "organization": "string",
      "years": "string",
      "details": "string"
    }
  ],
  "education": [
    {
      "school": "string",
      "degree": "string",
      "years": "string",
      "details": "string"
    }
  ],
  "awards": [
    {
      "award": "string",
      "issuer": "string",
      "year": 0,
      "details": "string"
    }
  ],
  "associations": [
    {
      "organization": "string",
      "role": "string",
      "years": "string",
      "details": "string"
    }
  ],
  "languages": [
    {
      "language": "string",
      "proficiency": "string"
    }
  ],
  "fees": [
    "string"
  ],
  "video_conferencing": [
    "string"
  ],
  "websites": [
    {
      "type": "string",
      "url": "https://example.com/...",
      "description": "string"
    }
  ],
  "social_profiles": [
    {
      "network": "string",
      "url": "https://example.com/..."
    }
  ],
  "badges": [
    "string"
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Justia Lawyer Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/justia/lawyers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
