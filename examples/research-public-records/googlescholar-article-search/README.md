# Google Scholar Article Search API: Python example

Search Google Scholar by keyword and get matching articles, books and citations with authors and their profile ids, publication venue, year, snippet, citation count, related and version links, and full-text PDF/HTML links.

A working Python example for the DataGuru **Google Scholar Article Search API**, a Google Scholar scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/googlescholar-article-search/
- Documentation: https://dataguru.cc/documentation/googlescholar-article-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlescholar/articles/search`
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
| `limit` | integer | no | Maximum number of results to return (1-20). Default: `10`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords, a title or an author, e.g. "attention is all you need". |
| `year_from` | integer | no | Only return works published in or after this year, e.g. 2020. |
| `year_to` | integer | no | Only return works published in or before this year, e.g. 2024. |

## Response

Top-level fields: `query`, `page`, `year_from`, `year_to`, `search_url`, `total_results`, `has_next_page`, `result_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "page": 0,
  "year_from": 0,
  "year_to": 0,
  "search_url": "https://example.com/...",
  "total_results": 0,
  "has_next_page": false,
  "result_count": 0,
  "results": [
    {
      "position": 0,
      "result_id": "1234567890",
      "title": "string",
      "url": "https://example.com/...",
      "type": "string",
      "authors": [
        {
          "name": "string",
          "author_id": "1234567890",
          "profile_url": "https://example.com/..."
        }
      ],
      "byline": "string",
      "publication": "string",
      "year": 0,
      "source": "string",
      "snippet": "string",
      "cited_by_count": 0,
      "cited_by_url": "https://example.com/...",
      "cites_id": "1234567890",
      "cluster_id": "1234567890",
      "related_articles_url": "https://example.com/...",
      "versions_count": 0,
      "versions_url": "https://example.com/...",
      "resources": [
        {
          "file_format": "string",
          "domain": "string",
          "url": "https://example.com/..."
        }
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Scholar Article Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlescholar/articles/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "attention is all you need"}'
```

## Related APIs

- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
