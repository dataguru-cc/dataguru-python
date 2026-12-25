# CourtListener Opinion Search API: Python example

Search CourtListener court opinions by keyword, court, judge, case name or filing date and get up to 20 of the newest matches with case names, courts, filing dates, text excerpts and links.

A working Python example for the DataGuru **CourtListener Opinion Search API**, a CourtListener scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/courtlistener-opinion-search/
- Documentation: https://dataguru.cc/documentation/courtlistener-opinion-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/courtlistener/opinions/search`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `case_name` | string | no | Only cases whose name matches this text, e.g. "microsoft". |
| `court` | string | no | Only these courts, as comma-separated CourtListener court IDs, e.g. "scotus" or "ca9,ca2". |
| `filed_after` | string | no | Only opinions filed on or after this date (YYYY-MM-DD). |
| `filed_before` | string | no | Only opinions filed on or before this date (YYYY-MM-DD). |
| `judge` | string | no | Only opinions by a judge with this name, e.g. "posner". |
| `limit` | integer | no | Maximum number of results to return (1-20, newest first). For older matches, set filed_before. Default: `20`. |
| `query` | string | yes | Search keywords, e.g. "antitrust". Supports quoted phrases and AND/OR. |
| `status` | string | no | Precedential status - published, unpublished or all. Default: `published`. |

## Response

Top-level fields: `query`, `filters`, `sort`, `source`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "antitrust",
  "filters": {
    "court": "scotus",
    "filed_after": "1990-01-01",
    "filed_before": "2024-12-31",
    "status": "published",
    "case_name": "Ohio",
    "judge": "Thomas"
  },
  "sort": "newest",
  "source": "CourtListener (Free Law Project)",
  "returned_results": 3,
  "results": [
    {
      "cluster_id": 4510626,
      "title": "Ohio v. American Express Co.",
      "court": "Supreme Court of the United States",
      "date_filed": "2018-06-25",
      "snippets": [
        "antisteering provisions vio- late §1 of the Sherman Antitrust Act. The District Court agreed, finding that"
      ],
      "url": "https://www.courtlistener.com/opinion/4510626/ohio-v-american-express-co/"
    },
    {
      "cluster_id": 4510530,
      "title": "Ohio v. American Express Co.",
      "court": "Supreme Court of the United States",
      "date_filed": "2018-06-25",
      "snippets": [
        "antisteering provisions vio- late §1 of the Sherman Antitrust Act. The District Court agreed, finding that"
      ],
      "url": "https://www.courtlistener.com/opinion/4510530/ohio-v-american-express-co/"
    },
    {
      "cluster_id": 4510625,
      "title": "Ohio v. American Express Co.",
      "court": "Supreme Court of the United States",
      "date_filed": "2018-06-25",
      "snippets": [
        "antisteering provisions vio- late §1 of the Sherman Antitrust Act. The District Court agreed, finding that"
      ],
      "url": "https://www.courtlistener.com/opinion/4510625/ohio-v-american-express-co/"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CourtListener Opinion Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/courtlistener/opinions/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "antitrust"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
