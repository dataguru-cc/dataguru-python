# PACER Docket Details API: Python example

Get a US federal court docket from PACER records in the free RECAP archive, with case name, docket number, court and the 30 most recent docket entries, their filing dates, docket text and document links.

A working Python example for the DataGuru **PACER Docket Details API**, a PACER scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pacer-docket-details/
- Documentation: https://dataguru.cc/documentation/pacer-docket-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pacer/dockets/details`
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
| `docket_url` | string | yes | RECAP docket URL from PACER Docket Search (e.g. https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/) or its numeric docket ID. |

## Response

Top-level fields: `docket_id`, `case_name`, `docket_number`, `court_id`, `docket_url`, `latest_entry_date`, `source`, `returned_entries`, `free_documents`, `entries`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "docket_id": 4214664,
  "case_name": "NATIONAL VETERANS LEGAL SERVICES PROGRAM v. United States",
  "docket_number": "1:16-cv-00745",
  "court_id": "dcd",
  "docket_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/",
  "latest_entry_date": "2026-06-12",
  "source": "RECAP Archive of PACER records (Free Law Project)",
  "returned_entries": 30,
  "free_documents": 20,
  "entries": [
    {
      "entry_number": 178,
      "date_filed": "2026-06-12",
      "description": "MANDATE of USCA as to 173 Notice of Appeal to the Federal Circuit filed by ERIC ALAN ISAACSON ; USCA Case Number 24-1757. (Attachments: # 1 USCA Judgment March 20, 2026)(zjm) (Entered: 06/17/2026)",
      "document_url": "https://storage.courtlistener.com/recap/gov.uscourts.dcd.178502/gov.uscourts.dcd.178502.178.0.pdf",
      "free_document": true,
      "entry_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/?order_by=desc#entry-178"
    },
    {
      "entry_number": 177,
      "date_filed": "2024-10-30",
      "description": "LEAVE TO FILE DENIED- Letter. This document is unavailable as the Court denied its filing. Pro Se party has been notified by first class mail. \"Leave to file DENIED.\" Signed by Judge Paul L. Friedman on 10/30/2024. (mg) (Entered: 10/30/2024)",
      "document_url": "https://ecf.dcd.uscourts.gov/doc1/045010995476?caseid=178502",
      "free_document": false,
      "entry_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/?order_by=desc#entry-177"
    },
    {
      "entry_number": 176,
      "date_filed": "2024-05-24",
      "description": "TRANSCRIPT OF STATUS CONFERENCE before Judge Paul L. Friedman held on 02/22/2023. Page Numbers: 1-13. Date of Issuance: 05/24/2024. Court Reporter: Sara Wick, telephone number 202-354-3284. Transcripts may be ordered by submitting the Transcript Order FormFor the first 90 days after this filing date, the transcript may be viewed at the courthouse at a public terminal or purchased from the court…",
      "document_url": "https://storage.courtlistener.com/recap/gov.uscourts.dcd.178502/gov.uscourts.dcd.178502.176.0.pdf",
      "free_document": true,
      "entry_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/?order_by=desc#entry-176"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PACER Docket Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pacer/dockets/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"docket_url": "https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
