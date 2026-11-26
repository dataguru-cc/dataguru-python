# Justia Lawyer Search API: Python example

Search Justia's US lawyer directory by state, city and practice area and get up to 40 lawyers per page with firms, phone numbers, addresses, ratings, experience, practice areas and law schools.

A working Python example for the DataGuru **Justia Lawyer Search API**, a Justia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/justia-lawyer-search/
- Documentation: https://dataguru.cc/documentation/justia-lawyer-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/justia/lawyers/search`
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
  "search_url": "https://example.com/...",
  "page_title": "string",
  "filters": {
    "state": "string",
    "city": "string",
    "practice_area": "string"
  },
  "page": 0,
  "has_next_page": false,
  "returned_results": 0,
  "results": [
    {
      "profile_id": 0,
      "name": "string",
      "profile_url": "https://example.com/...",
      "photo_url": "https://example.com/...",
      "firm": "string",
      "phone": "string",
      "address": {
        "street": "string",
        "city": "string",
        "region": "string",
        "postal_code": "string",
        "country": "string"
      },
      "latitude": 0.0,
      "longitude": 0.0,
      "years_experience": 0,
      "summary": "string",
      "practice_areas": [
        "string"
      ],
      "law_schools": [
        "string"
      ],
      "free_consultation": false,
      "claimed_profile": false,
      "badges": [
        "string"
      ],
      "rating": 0.0,
      "rating_label": "string",
      "peer_reviews": 0
    }
  ],
  "featured": [
    {
      "profile_id": 0,
      "name": "string",
      "profile_url": "https://example.com/...",
      "photo_url": "https://example.com/...",
      "phone": "string",
      "serving": "string",
      "tagline": "string",
      "description": "string",
      "website": "string",
      "free_consultation": false,
      "rating": 0.0,
      "rating_label": "string",
      "peer_reviews": 0
    }
  ],
  "error": "string",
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
