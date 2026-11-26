# Google Patents Patent Details API: Python example

Get a patent's full record from its Google Patents URL or publication number, including abstract, claims, description, inventors, assignees, key dates, legal status and expiration, CPC classifications, citations, cited-by, similar documents, legal events, family and drawings.

A working Python example for the DataGuru **Google Patents Patent Details API**, a Google Patents scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/googlepatents-patent-details/
- Documentation: https://dataguru.cc/documentation/googlepatents-patent-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlepatents/patents/details`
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
| `patent_url` | string | yes | Google Patents URL (e.g. https://patents.google.com/patent/US5812678A/en) or a publication number such as US5812678A. |

## Response

Top-level fields: `publication_number`, `title`, `url`, `country_code`, `country_name`, `kind_code`, `publication_type`, `application_number`, `inventors`, `original_assignees`, `current_assignees`, `priority_date`, `filing_date`, `publication_date`, `grant_date`, `expiration_date`, `legal_status`, `translated_from`, `abstract`, `claims_count`, `claims`, `description`, `prior_art_keywords`, `prior_art_date`, `classifications`, `landscapes`, `pdf_url`, `images`, `external_links`, `events`, `citations`, `cited_by`, `non_patent_citations`, `similar_documents`, `legal_events`, `family`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "publication_number": "string",
  "title": "string",
  "url": "https://example.com/...",
  "country_code": "string",
  "country_name": "string",
  "kind_code": "string",
  "publication_type": "string",
  "application_number": "string",
  "inventors": [
    "string"
  ],
  "original_assignees": [
    "string"
  ],
  "current_assignees": [
    "string"
  ],
  "priority_date": "2026-01-01T12:00:00Z",
  "filing_date": "2026-01-01T12:00:00Z",
  "publication_date": "2026-01-01T12:00:00Z",
  "grant_date": "2026-01-01T12:00:00Z",
  "expiration_date": "2026-01-01T12:00:00Z",
  "legal_status": "string",
  "translated_from": "string",
  "abstract": "string",
  "claims_count": 0,
  "claims": [
    {
      "number": 0,
      "text": "string",
      "dependent": false,
      "depends_on": [
        0
      ]
    }
  ],
  "description": "string",
  "prior_art_keywords": [
    "string"
  ],
  "prior_art_date": "2026-01-01T12:00:00Z",
  "classifications": [
    {
      "code": "string",
      "description": "string",
      "is_first": false,
      "hierarchy": [
        {
          "code": "string",
          "description": "string"
        }
      ]
    }
  ],
  "landscapes": [
    "string"
  ],
  "pdf_url": "https://example.com/...",
  "images": [
    {
      "thumbnail_url": "https://example.com/...",
      "full_url": "https://example.com/..."
    }
  ],
  "external_links": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "events": [
    {
      "date": "2026-01-01T12:00:00Z",
      "title": "string",
      "type": "string",
      "critical": false,
      "current": false
    }
  ],
  "citations": [
    {
      "publication_number": "string",
      "url": "https://example.com/...",
      "examiner_cited": false,
      "priority_date": "2026-01-01T12:00:00Z",
      "publication_date": "2026-01-01T12:00:00Z",
      "assignee": "string",
      "title": "string"
    }
  ],
  "cited_by": [
    {
      "publication_number": "string",
      "url": "https://example.com/...",
      "examiner_cited": false,
      "priority_date": "2026-01-01T12:00:00Z",
      "publication_date": "2026-01-01T12:00:00Z",
      "assignee": "string",
      "title": "string"
    }
  ],
  "non_patent_citations": [
    "string"
  ],
  "similar_documents": [
    {
      "publication_number": "string",
      "is_patent": false,
      "url": "https://example.com/...",
      "publication_date": "2026-01-01T12:00:00Z",
      "title": "string"
    }
  ],
  "legal_events": [
    {
      "date": "2026-01-01T12:00:00Z",
      "code": "string",
      "title": "string",
      "description": "string"
    }
  ],
  "family": {
    "family_id": "1234567890",
    "applications": [
      {
        "application_number": "string",
        "legal_status": "string",
        "representative_publication": "string",
        "priority_date": "2026-01-01T12:00:00Z",
        "filing_date": "2026-01-01T12:00:00Z",
        "title": "string"
      }
    ],
    "country_status": [
      {
        "country_code": "string",
        "count": 0,
        "publications": [
          "string"
        ]
      }
    ]
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Patents Patent Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlepatents/patents/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"patent_url": "https://patents.google.com/patent/US5812678A/en"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
