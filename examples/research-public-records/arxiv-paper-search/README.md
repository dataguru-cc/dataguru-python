# arXiv Paper Search API: Python example

Search arXiv by keyword and get matching preprints with titles, authors, abstracts, categories, submission and update dates, journal references, DOIs and PDF links.

A working Python example for the DataGuru **arXiv Paper Search API**, a arXiv scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/arxiv-paper-search/
- Documentation: https://dataguru.cc/documentation/arxiv-paper-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/arxiv/papers/search`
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
| `category` | string | no | Only return papers in this arXiv category, e.g. cs.CL, math.CO, hep-th or astro-ph.GA. |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "attention transformer", or an arXiv query such as "ti:transformer AND au:vaswani". |
| `sort` | string | no | Result order - relevance (best match first), date (newest submissions first) or updated (most recently revised first). Default: `relevance`. |

## Response

Top-level fields: `query`, `search_query`, `category`, `sort`, `page`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "search_query": "string",
  "category": "string",
  "sort": "relevance",
  "page": 0,
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "arxiv_id": "1234567890",
      "version": "string",
      "title": "string",
      "abstract": "string",
      "authors": [
        "string"
      ],
      "published": "string",
      "updated": "string",
      "primary_category": "string",
      "categories": [
        "string"
      ],
      "comment": "string",
      "journal_ref": "string",
      "doi": "string",
      "doi_url": "https://example.com/...",
      "url": "https://example.com/...",
      "pdf_url": "https://example.com/..."
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "arXiv Paper Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/arxiv/papers/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "attention transformer"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
