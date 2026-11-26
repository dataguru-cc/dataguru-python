# PubMed Article Details API: Python example

Get a PubMed article's full record, including abstract sections, authors with affiliations and ORCID iDs, journal details, MeSH terms, keywords, chemicals, grants, references, citing articles, DOI and free full-text links.

A working Python example for the DataGuru **PubMed Article Details API**, a PubMed scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pubmed-article-details/
- Documentation: https://dataguru.cc/documentation/pubmed-article-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pubmed/articles/details`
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
| `article_url` | string | yes | PubMed article URL (e.g. https://pubmed.ncbi.nlm.nih.gov/31452104/) or the numeric PMID. |

## Response

Top-level fields: `pmid`, `title`, `abstract`, `abstract_sections`, `copyright`, `authors`, `journal`, `volume`, `issue`, `pages`, `pub_date`, `pub_date_iso`, `year`, `electronic_pub_date`, `doi`, `pmcid`, `pii`, `publication_types`, `language`, `keywords`, `mesh_terms`, `chemicals`, `grants`, `publication_status`, `history`, `references`, `references_count`, `cited_by_count`, `cited_by`, `url`, `doi_url`, `pmc_url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "pmid": "1234567890",
  "title": "string",
  "abstract": "string",
  "abstract_sections": [
    {
      "label": "string",
      "text": "string"
    }
  ],
  "copyright": "string",
  "authors": [
    {
      "name": "string",
      "last_name": "string",
      "fore_name": "string",
      "initials": "string",
      "suffix": "string",
      "is_collective": false,
      "affiliations": [
        "string"
      ],
      "orcid": "1234567890"
    }
  ],
  "journal": {
    "title": "string",
    "iso_abbreviation": "string",
    "medline_abbreviation": "string",
    "issn_print": "string",
    "issn_electronic": "string",
    "country": "string",
    "nlm_id": "1234567890"
  },
  "volume": "string",
  "issue": "string",
  "pages": "string",
  "pub_date": "2026-01-01T12:00:00Z",
  "pub_date_iso": "string",
  "year": 0,
  "electronic_pub_date": "2026-01-01T12:00:00Z",
  "doi": "string",
  "pmcid": "1234567890",
  "pii": "string",
  "publication_types": [
    "string"
  ],
  "language": [
    "string"
  ],
  "keywords": [
    "string"
  ],
  "mesh_terms": [
    {
      "descriptor": "string",
      "ui": "string",
      "major_topic": false,
      "qualifiers": [
        "string"
      ]
    }
  ],
  "chemicals": [
    "string"
  ],
  "grants": [
    {
      "grant_id": "1234567890",
      "agency": "string",
      "country": "string"
    }
  ],
  "publication_status": "string",
  "history": {},
  "references": [
    {
      "citation": "string",
      "pmid": "1234567890",
      "doi": "string",
      "pmcid": "1234567890"
    }
  ],
  "references_count": 0,
  "cited_by_count": 0,
  "cited_by": [
    "string"
  ],
  "url": "https://example.com/...",
  "doi_url": "https://example.com/...",
  "pmc_url": "https://example.com/...",
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PubMed Article Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pubmed/articles/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"article_url": "https://pubmed.ncbi.nlm.nih.gov/31452104/"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
