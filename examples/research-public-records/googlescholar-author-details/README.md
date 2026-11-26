# Google Scholar Author Details API: Python example

Get a researcher's Google Scholar profile, including affiliation, verified email domain, homepage, research interests, citation count, h-index and i10-index, citations per year, co-authors and publications with citation counts.

A working Python example for the DataGuru **Google Scholar Author Details API**, a Google Scholar scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/googlescholar-author-details/
- Documentation: https://dataguru.cc/documentation/googlescholar-author-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlescholar/authors/details`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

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
| `author_url` | string | yes | Google Scholar profile URL (e.g. https://scholar.google.com/citations?user=JicYPdAAAAAJ) or the 12-character author id. |
| `limit` | integer | no | Maximum number of publications to return (1-100). Default: `20`. |
| `sort` | string | no | Publication order - cited (most cited first), year (newest first) or title. Default: `cited`. |

## Response

Top-level fields: `author_id`, `name`, `profile_url`, `affiliation`, `organization`, `email_domain`, `homepage`, `photo`, `interests`, `metrics`, `citations_per_year`, `co_authors`, `sort`, `publication_count`, `publications`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "author_id": "1234567890",
  "name": "string",
  "profile_url": "https://example.com/...",
  "affiliation": "string",
  "organization": {
    "name": "string",
    "org_id": "1234567890",
    "url": "https://example.com/..."
  },
  "email_domain": "user@example.com",
  "homepage": "string",
  "photo": "string",
  "interests": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "metrics": {
    "recent_since_year": 0,
    "citations": {
      "all": 0,
      "recent": 0
    },
    "h_index": {
      "all": 0,
      "recent": 0
    },
    "i10_index": {
      "all": 0,
      "recent": 0
    }
  },
  "citations_per_year": [
    {
      "year": 0,
      "citations": 0
    }
  ],
  "co_authors": [
    {
      "name": "string",
      "author_id": "1234567890",
      "affiliation": "string",
      "email_domain": "user@example.com",
      "profile_url": "https://example.com/..."
    }
  ],
  "sort": "cited",
  "publication_count": 0,
  "publications": [
    {
      "position": 0,
      "title": "string",
      "citation_id": "1234567890",
      "url": "https://example.com/...",
      "authors": "string",
      "publication": "string",
      "year": 0,
      "cited_by_count": 0,
      "cited_by_url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Scholar Author Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlescholar/authors/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"author_url": "https://scholar.google.com/citations?user=JicYPdAAAAAJ"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
