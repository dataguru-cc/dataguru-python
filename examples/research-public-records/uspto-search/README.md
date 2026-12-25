# USPTO Patent & Trademark Search API: Python example

Search USPTO patents (PPUBS) and/or trademark records (TTABVUE/TSDR raw HTML) by keyword, owner, or serial/patent number.

A working Python example for the DataGuru **USPTO Patent & Trademark Search API**, a USPTO scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/uspto-search/
- Documentation: https://dataguru.cc/documentation/uspto-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/search`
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
| `limit` | integer | no | Maximum results per record type Default: `25`. |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | Search query, BRS expression (e.g. Apple.as.), brand name, or patent/serial number |
| `record_type` | string | no | Record scope to search (all, patent, or trademark) Default: `all`. |
| `sort` | string | no | Patent sort order, score desc (relevance, default) or date_publ desc (newest first) |

## Response

Top-level fields: `query`, `record_type`, `page`, `limit`, `total_patent_results`, `total_trademark_results`, `patents`, `trademarks`, `errors`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "nike",
  "record_type": "all",
  "page": 1,
  "limit": 10,
  "total_patent_results": 30782,
  "total_trademark_results": 100,
  "patents": [
    {
      "guid": "US-RE44851-E",
      "patent_application_number": "13/485167",
      "publication_number": "USRE44851E",
      "kind_code": "E",
      "title": "Flexible material",
      "inventor_names": [
        "Taylor; David Stirling"
      ],
      "assignee_applicant_name": "Stirling Mouldings Limited",
      "filing_date": "2012-05-31",
      "publication_date": "2014-04-22",
      "classification_codes": {
        "cpc": [
          "B32B5/245",
          "B63C9/093",
          "B32B3/16",
          "A41D31/285",
          "B32B5/026"
        ],
        "ipc": [
          "B32B38/04"
        ]
      },
      "database": "USPAT",
      "prior_art_citations": [
        "2751609",
        "2785739",
        "3020186",
        "3137746",
        "3285768"
      ],
      "url": "https://ppubs.uspto.gov/pubwebapp/static/pages/ppubsbasic.html?num=RE44851"
    },
    {
      "guid": "US-RE43994-E",
      "patent_application_number": "12/642550",
      "publication_number": "USRE43994E",
      "kind_code": "E",
      "title": "Flexible material",
      "inventor_names": [
        "Taylor; David Stirling"
      ],
      "assignee_applicant_name": "Stirling Mouldings Limited",
      "filing_date": "2000-07-13",
      "publication_date": "2013-02-12",
      "classification_codes": {
        "cpc": [
          "B63C9/093",
          "B32B5/245",
          "A41D13/0156",
          "B32B5/18",
          "A41D31/285"
        ],
        "ipc": [
          "B32B38/04"
        ]
      },
      "database": "USPAT",
      "prior_art_citations": [
        "2751609",
        "2785739",
        "3020186",
        "3137746",
        "3285768"
      ],
      "url": "https://ppubs.uspto.gov/pubwebapp/static/pages/ppubsbasic.html?num=RE43994"
    },
    {
      "guid": "US-RE43441-E",
      "patent_application_number": "13/107688",
      "publication_number": "USRE43441E",
      "kind_code": "E",
      "title": "Flexible material",
      "inventor_names": [
        "Taylor; David Stirling"
      ],
      "assignee_applicant_name": "Stirling Mouldings Limited",
      "filing_date": "2000-07-13",
      "publication_date": "2012-06-05",
      "classification_codes": {
        "cpc": [
          "B32B5/026",
          "B32B5/245",
          "A41D13/05",
          "A41D31/285",
          "B32B3/18"
        ],
        "ipc": [
          "B32B38/04"
        ]
      },
      "database": "USPAT",
      "prior_art_citations": [
        "2751609",
        "2785739",
        "3020186",
        "3137746",
        "3285768"
      ],
      "url": "https://ppubs.uspto.gov/pubwebapp/static/pages/ppubsbasic.html?num=RE43441"
    }
  ],
  "trademarks": [
    {
      "serial_number": "50128188",
      "registration_number": null,
      "wordmark": "ACGXSQW",
      "proceeding_number": "50128188",
      "filing_date": "12/09/2026",
      "owners": "Yumei Shi",
      "opposing_party": "Nike, Inc.",
      "tsdr_url": "https://tsdr.uspto.gov/#caseNumber=50128188&caseType=SERIAL_NO&searchType=statusSearch"
    },
    {
      "serial_number": "99880494",
      "registration_number": null,
      "wordmark": "VANN JUST DID IT",
      "proceeding_number": "91312277",
      "filing_date": "12/02/2026",
      "owners": "John Vann",
      "opposing_party": "Nike, Inc.",
      "tsdr_url": "https://tsdr.uspto.gov/#caseNumber=99880494&caseType=SERIAL_NO&searchType=statusSearch"
    },
    {
      "serial_number": null,
      "registration_number": "4350316",
      "wordmark": "JUST DO IT",
      "proceeding_number": "91312277",
      "filing_date": "12/02/2026",
      "owners": "Nike, Inc.",
      "opposing_party": "John Vann",
      "tsdr_url": "https://tsdr.uspto.gov/#caseNumber=4350316&caseType=US_REGISTRATION_NO&searchType=statusSearch"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "USPTO Patent & Trademark Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/uspto/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "nike", "limit": 10}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
