# Google Patents Patent Search API: Python example

Search Google Patents by keyword and get matching patents and applications with publication numbers, titles, snippets, inventors, assignees, priority, filing, grant and publication dates, PDF and drawing links, family status by country and the top assignees, inventors and CPC classes.

A working Python example for the DataGuru **Google Patents Patent Search API**, a Google Patents scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/googlepatents-patent-search/
- Documentation: https://dataguru.cc/documentation/googlepatents-patent-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlepatents/patents/search`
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
| `assignee` | string | no | Only return publications assigned to this company or person, e.g. "Bose Corporation". |
| `country` | string | no | Only return publications from these patent offices, e.g. US, EP, WO or CN (comma-separated for several, e.g. "US,EP"). |
| `date_from` | string | no | Only return publications with a priority date on or after this date (YYYY-MM-DD). |
| `date_to` | string | no | Only return publications with a priority date on or before this date (YYYY-MM-DD). |
| `inventor` | string | no | Only return publications naming this inventor. |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `patent_type` | string | no | Only return utility patents (patent) or design patents (design). |
| `query` | string | yes | Search keywords, e.g. "noise cancellation headphones". |
| `sort` | string | no | Result order - relevance (best match first), new (newest first) or old (oldest first). Default: `relevance`. |
| `status` | string | no | Only return granted patents (grant) or applications (application). |

## Response

Top-level fields: `query`, `page`, `total_results`, `total_pages`, `returned_results`, `search_url`, `results`, `top_assignees`, `top_inventors`, `top_cpc_classes`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "page": 0,
  "total_results": 0,
  "total_pages": 0,
  "returned_results": 0,
  "search_url": "https://example.com/...",
  "results": [
    {
      "rank": 0,
      "publication_number": "string",
      "title": "string",
      "snippet": "string",
      "url": "https://example.com/...",
      "priority_date": "2026-01-01T12:00:00Z",
      "filing_date": "2026-01-01T12:00:00Z",
      "grant_date": "2026-01-01T12:00:00Z",
      "publication_date": "2026-01-01T12:00:00Z",
      "inventor": "string",
      "assignee": "string",
      "language": "string",
      "pdf_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/...",
      "figures": [
        {
          "thumbnail_url": "https://example.com/...",
          "full_url": "https://example.com/..."
        }
      ],
      "family_status": [
        {
          "country_code": "string",
          "state": "string"
        }
      ],
      "is_similar_document": false
    }
  ],
  "top_assignees": [
    {
      "name": "string",
      "count": 0
    }
  ],
  "top_inventors": [
    {
      "name": "string",
      "count": 0
    }
  ],
  "top_cpc_classes": [
    {
      "name": "string",
      "count": 0
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Patents Patent Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlepatents/patents/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "noise cancellation headphones"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
