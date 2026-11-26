# arXiv Paper Details API: Python example

Get an arXiv paper's full record, including abstract, authors, subjects, submission and revision dates, version history, comments, journal reference, DOI, license and PDF, HTML and source links.

A working Python example for the DataGuru **arXiv Paper Details API**, a arXiv scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/arxiv-paper-details/
- Documentation: https://dataguru.cc/documentation/arxiv-paper-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/arxiv/papers/details`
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
| `paper_url` | string | yes | arXiv paper URL (e.g. https://arxiv.org/abs/1706.03762 or a /pdf/ link) or an arXiv id such as 1706.03762 or hep-th/9901001. |

## Response

Top-level fields: `arxiv_id`, `version`, `latest_version`, `title`, `abstract`, `authors`, `submitter`, `published`, `updated`, `primary_category`, `categories`, `subjects`, `comment`, `journal_ref`, `report_number`, `msc_class`, `acm_class`, `doi`, `doi_url`, `arxiv_doi`, `license`, `versions`, `url`, `pdf_url`, `html_url`, `source_url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "arxiv_id": "1234567890",
  "version": "string",
  "latest_version": "string",
  "title": "string",
  "abstract": "string",
  "authors": [
    {
      "name": "string",
      "affiliations": [
        "string"
      ]
    }
  ],
  "submitter": "string",
  "published": "string",
  "updated": "string",
  "primary_category": "string",
  "categories": [
    "string"
  ],
  "subjects": [
    {
      "name": "string",
      "code": "string"
    }
  ],
  "comment": "string",
  "journal_ref": "string",
  "report_number": "string",
  "msc_class": "string",
  "acm_class": "string",
  "doi": "string",
  "doi_url": "https://example.com/...",
  "arxiv_doi": "string",
  "license": "string",
  "versions": [
    {
      "version": "string",
      "date": "2026-01-01T12:00:00Z",
      "size": "string"
    }
  ],
  "url": "https://example.com/...",
  "pdf_url": "https://example.com/...",
  "html_url": "https://example.com/...",
  "source_url": "https://example.com/...",
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "arXiv Paper Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/arxiv/papers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"paper_url": "https://arxiv.org/abs/1706.03762"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
