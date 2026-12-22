# USPTO Trademark Details API: Python example

Extract full trademark status, owner, goods & services classes, prosecution history, and file-wrapper documents from USPTO TSDR.

A working Python example for the DataGuru **USPTO Trademark Details API**, a USPTO scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/uspto-trademark-details/
- Documentation: https://dataguru.cc/documentation/uspto-trademark-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/trademark-details`
- Price: $0.0018 per successful request ($1.80 per 1,000). New accounts get $1.00 of free credit.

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
| `include_documents` | boolean | no | Include trademark file-wrapper document list from TSDR docsview Default: `True`. |
| `target` | string | yes | Trademark serial number, registration number, or TSDR URL (e.g. sn88888888, rn6865381) |

## Response

Top-level fields: `serial_number`, `registration_number`, `wordmark`, `mark_literal_elements`, `register`, `mark_type`, `mark_drawing_type`, `standard_character_claim`, `status`, `tm5_status_descriptor`, `status_date`, `filing_date`, `registration_date`, `publication_date`, `notice_of_allowance_date`, `date_abandoned`, `goods_and_services`, `owner`, `attorney`, `correspondent`, `tm_staff`, `prosecution_history`, `documents`, `image_url`, `url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "serial_number": "88888888",
  "registration_number": null,
  "wordmark": "SEEK BEAUTY",
  "mark_literal_elements": "SEEK BEAUTY",
  "register": "Principal",
  "mark_type": "Service Mark",
  "mark_drawing_type": "4 - STANDARD CHARACTER MARK",
  "standard_character_claim": "Yes. The mark consists of standard characters without claim to any particular font style, size, or color.",
  "status": "Abandoned because no Statement of Use or Extension Request timely filed after Notice of Allowance was issued. To view all documents in this file, click on the Trademark Document Retrieval link at the top of this page.",
  "tm5_status_descriptor": "DEAD/APPLICATION/Refused/Dismissed or Invalidated",
  "status_date": "Dec. 12, 2022",
  "filing_date": "Apr. 27, 2020",
  "registration_date": null,
  "publication_date": "Sep. 14, 2021",
  "notice_of_allowance_date": "Nov. 09, 2021",
  "date_abandoned": "Dec. 12, 2022",
  "goods_and_services": [
    {
      "international_class": "036 - Primary Class",
      "us_classes": "100, 101, 102",
      "class_status": "ACTIVE",
      "description": "Real estate services, namely, property management services for condominium buildings; Real estate services, namely, property management services for apartment buildings; Real estate services, namely, property management services for parking garages; Real estate services, namely, property management services for parking lots; Real estate services, namely, property management services for retail…"
    },
    {
      "international_class": "039 - Primary Class",
      "us_classes": "100, 105",
      "class_status": "ACTIVE",
      "description": "Leasing of garage space; Parking garage services; Parking lot services; Parking space rental; Valet parking; Vehicle parking; Rental of garage space"
    }
  ],
  "owner": {
    "name": "1000 South Michigan Equities, LLC",
    "address": "c/o Time Equities 55 Fifth Avenue, 15th Floor New York, NEW YORK UNITED STATES 10003",
    "legal_entity_type": "LIMITED LIABILITY COMPANY",
    "state_or_country": "DELAWARE"
  },
  "attorney": {
    "name": "Matthew J. Levinstein",
    "docket_number": "134843.01130",
    "email": "name@example.com"
  },
  "correspondent": {
    "name_address": "Matthew J. Levinstein GREENBERG TRAURIG, LLP 77 W. WACKER DRIVE SUITE 3100 CHICAGO, ILLINOIS UNITED STATES 60601",
    "phone": "+1 555-0100",
    "email": "name@example.com name@example.com name@example.com"
  },
  "tm_staff": {
    "examining_attorney": "NADELMAN, ANDREA KOYNER",
    "law_office": "LAW OFFICE 110",
    "current_location": "INTENT TO USE SECTION"
  },
  "prosecution_history": [
    {
      "date": "Dec. 12, 2022",
      "description": "ABANDONMENT NOTICE E-MAILED - NO USE STATEMENT FILED",
      "proceeding_number": null
    },
    {
      "date": "Dec. 12, 2022",
      "description": "ABANDONMENT - NO USE STATEMENT FILED",
      "proceeding_number": null
    },
    {
      "date": "May 11, 2022",
      "description": "NOTICE OF APPROVAL OF EXTENSION REQUEST E-MAILED",
      "proceeding_number": null
    }
  ],
  "image_url": "https://tsdr.uspto.gov/img/sn88888888/large",
  "url": "https://tsdr.uspto.gov/#caseNumber=88888888&caseType=SERIAL_NO&searchType=statusSearch",
  "documents": [
    {
      "date": "Dec. 13, 2022",
      "description": "ITU Unit Action",
      "category": "",
      "document_type": "MULTI"
    },
    {
      "date": "Dec. 12, 2022",
      "description": "Notice of Abandonment",
      "category": "",
      "document_type": "XML"
    },
    {
      "date": "May 11, 2022",
      "description": "ITU Unit Action",
      "category": "",
      "document_type": "MULTI"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "USPTO Trademark Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/uspto/trademark-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "sn88888888"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
