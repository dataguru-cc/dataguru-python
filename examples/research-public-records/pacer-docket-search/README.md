# PACER Docket Search API: Python example

Search US federal court filings from PACER records in the free RECAP archive by keyword, court, case name, docket number, party or filing date and get up to 20 of the newest matching documents with case names, courts, filing dates, text excerpts and docket links.

A working Python example for the DataGuru **PACER Docket Search API**, a PACER scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pacer-docket-search/
- Documentation: https://dataguru.cc/documentation/pacer-docket-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pacer/dockets/search`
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
| `case_name` | string | no | Only cases whose name matches this text, e.g. "Apple". |
| `court` | string | no | Only these courts, as comma-separated court IDs, e.g. "nysd" or "cand,txwd". |
| `docket_number` | string | no | Only the case with this docket number, e.g. "1:16-cv-00745". |
| `filed_after` | string | no | Only documents filed on or after this date (YYYY-MM-DD). |
| `filed_before` | string | no | Only documents filed on or before this date (YYYY-MM-DD). |
| `limit` | integer | no | Maximum number of filings to return (1-20, newest first). For older filings, set filed_before. Default: `20`. |
| `nature_of_suit` | string | no | Only cases of this nature of suit, e.g. "Patent" or "Civil Rights". |
| `party_name` | string | no | Only cases with a party of this name, e.g. "Amazon.com, Inc.". |
| `query` | string | no | Search keywords in the filed documents, e.g. "motion to dismiss". Supports quoted phrases and AND/OR. Optional when case_name, docket_number or party_name is set. |

## Response

Top-level fields: `query`, `filters`, `sort`, `source`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "summary judgment",
  "filters": {
    "court": "cand",
    "case_name": "Google",
    "docket_number": "",
    "party_name": "Google",
    "nature_of_suit": "Patent",
    "filed_after": "2015-01-01",
    "filed_before": "2024-12-31"
  },
  "sort": "newest",
  "source": "RECAP Archive of PACER records (Free Law Project)",
  "returned_results": 20,
  "results": [
    {
      "case_name": "Google LLC v. Sonos, Inc.",
      "court": "District Court, N.D. California",
      "date_filed": "2024-12-02",
      "docket_id": 17242661,
      "document_number": 234,
      "attachment_number": null,
      "snippets": [
        "NORTHERN DISTRICT OF CALIFORNIA 13 SAN FRANCISCO DIVISION 14 GOOGLE LLC, Case No. 3:20-cv-03845-EMC 15 Plaintiff, [PROPOSED] FINAL JUDGMENT 16 v. 17 SONOS, INC., 18 Defendant. 19 20 21 22 23 24 25 26 27 28 [PROPOSED] FINAL JUDGMENT Case 3:20-cv-03845-EMC Document 234"
      ],
      "document_url": "https://www.courtlistener.com/docket/17242661/234/google-llc-v-sonos-inc/",
      "docket_url": "https://www.courtlistener.com/docket/17242661/google-llc-v-sonos-inc/"
    },
    {
      "case_name": "Google LLC v. Sonos, Inc.",
      "court": "District Court, N.D. California",
      "date_filed": "2024-11-26",
      "docket_id": 17242661,
      "document_number": 233,
      "attachment_number": 1,
      "snippets": [
        "NORTHERN DISTRICT OF CALIFORNIA 13 SAN FRANCISCO DIVISION 14 GOOGLE LLC, Case No. 3:20-cv-03845-EMC 15 Plaintiff, [PROPOSED] FINAL JUDGMENT 16 v. 17 SONOS, INC., 18 Defendant. 19 20 21 22 23 24 25 26 27 28 [PROPOSED] FINAL JUDGMENT Case 3:20-cv-03845-EMC Document 233-1"
      ],
      "document_url": "https://www.courtlistener.com/docket/17242661/233/1/google-llc-v-sonos-inc/",
      "docket_url": "https://www.courtlistener.com/docket/17242661/google-llc-v-sonos-inc/"
    },
    {
      "case_name": "Google LLC v. Sonos, Inc.",
      "court": "District Court, N.D. California",
      "date_filed": "2024-11-05",
      "docket_id": 17242661,
      "document_number": 232,
      "attachment_number": null,
      "snippets": [
        "Clerk: Vicky Ayala Court Reporter: Marla Knox PROCEEDINGS HELD VIA ZOOM WEBINAR Status Conference – held SUMMARY Parties stated appearances. Parties agreed nothing remains in this Court but to file judgment. Court ordered parties to prepare proposed judgment for Court approval."
      ],
      "document_url": "https://www.courtlistener.com/docket/17242661/232/google-llc-v-sonos-inc/",
      "docket_url": "https://www.courtlistener.com/docket/17242661/google-llc-v-sonos-inc/"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PACER Docket Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pacer/dockets/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "motion to dismiss", "limit": 5}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
