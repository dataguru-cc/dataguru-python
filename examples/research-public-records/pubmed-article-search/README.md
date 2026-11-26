# PubMed Article Search API: Python example

Search PubMed by keyword and get matching biomedical articles with titles, authors, journal, publication date, abstract, keywords, publication types, DOI and free full-text links.

A working Python example for the DataGuru **PubMed Article Search API**, a PubMed scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pubmed-article-search/
- Documentation: https://dataguru.cc/documentation/pubmed-article-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pubmed/articles/search`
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
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords or a PubMed query, e.g. "crispr gene therapy" or "covid-19[ti] AND vaccine". |
| `sort` | string | no | Result order - relevance (best match first) or date (newest first). Default: `relevance`. |
| `year_from` | integer | no | Only return articles published in or after this year, e.g. 2020. |
| `year_to` | integer | no | Only return articles published in or before this year, e.g. 2024. |

## Response

Top-level fields: `query`, `query_translation`, `sort`, `page`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "query_translation": "string",
  "sort": "relevance",
  "page": 0,
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "pmid": "1234567890",
      "title": "string",
      "abstract": "string",
      "authors": [
        "string"
      ],
      "journal": "string",
      "journal_abbreviation": "string",
      "volume": "string",
      "issue": "string",
      "pages": "string",
      "pub_date": "2026-01-01T12:00:00Z",
      "pub_date_iso": "string",
      "year": 0,
      "doi": "string",
      "pmcid": "1234567890",
      "publication_types": [
        "string"
      ],
      "language": [
        "string"
      ],
      "keywords": [
        "string"
      ],
      "url": "https://example.com/...",
      "doi_url": "https://example.com/...",
      "pmc_url": "https://example.com/..."
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PubMed Article Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pubmed/articles/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "crispr gene therapy"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
