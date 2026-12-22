# USPTO Patent Details API: Python example

Extract full patent metadata, abstract, claims, description, classifications, and prior art citations from USPTO PPUBS.

A working Python example for the DataGuru **USPTO Patent Details API**, a USPTO scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/uspto-patent-details/
- Documentation: https://dataguru.cc/documentation/uspto-patent-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/patent-details`
- Price: $0.0015 per successful request ($1.50 per 1,000). New accounts get $1.00 of free credit.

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
| `target` | string | yes | Patent publication number, application number, or PPUBS URL (e.g. US-11000000-B2, 16/568903) |

## Response

Top-level fields: `guid`, `patent_application_number`, `publication_number`, `kind_code`, `title`, `abstract`, `inventor_names`, `assignee_applicant_name`, `assignees`, `applicants`, `priority_date`, `filing_date`, `publication_date`, `classification_codes`, `full_claims_text`, `claims`, `description_text`, `prior_art_citations`, `legal_status`, `examiners`, `attorney_or_firm`, `term_of_patent_grant`, `continuity_data`, `url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "guid": "US-11000000-B2",
  "patent_application_number": "16/568903",
  "publication_number": "US11000000B2",
  "kind_code": "B2",
  "title": "Repositioning wires and methods for repositioning prosthetic heart valve devices within a heart chamber and related systems, devices and methods",
  "abstract": "The invention provides methods, devices and systems for delivering, positioning and/or repositioning an expandable prosthetic heart valve in a patient's heart chamber. At least one non-looped wire and looped wire pair is operatively connected with an expanded prosthetic heart valve that is collapsed within a delivery catheter lumen having its distal end positioned in the subject heart chamber…",
  "inventor_names": [
    "Diedering; Jason S.",
    "Kumar; Saravana B."
  ],
  "assignee_applicant_name": "4C Medical Technologies, Inc.",
  "assignees": [
    "4C Medical Technologies, Inc."
  ],
  "applicants": [
    "4C MEDICAL TECHNOLOGIES, INC."
  ],
  "priority_date": null,
  "filing_date": "2019-09-12",
  "publication_date": "2021-05-11",
  "classification_codes": {
    "cpc": [
      "A61F",
      "A61F2/90",
      "A61F2/243",
      "A61F2/966",
      "A61F2/2439"
    ],
    "ipc": [
      "A61F2/90",
      "A61F2/966"
    ],
    "uspc": []
  },
  "full_claims_text": "1. A method for delivering, positioning and/or repositioning a collapsible and expandable stent having a stent frame within a patient's heart chamber, comprising: providing at least three non-looped wire and looped wire pairs, wherein a distal end of each of the at least three wire pairs is operatively and releasably connected with a corresponding junction between two struts of the stent such…",
  "claims": [
    "1. A method for delivering, positioning and/or repositioning a collapsible and expandable stent having a stent frame within a patient's heart chamber, comprising: providing at least three non-looped wire and looped wire pairs, wherein a distal end of each of the at least three wire pairs is operatively and releasably connected with a corresponding junction between two struts of the stent such…",
    "2. The method of claim 1, wherein the patient's heart chamber comprises the left atrium and the delivery catheter is positioned to provide a transseptal delivery of the expanded stent into the left atrium.",
    "3. The method of claim 2, wherein the stent comprises a lower end and an upper end, wherein the lower end is positioned adjacent to the patient's native mitral valve.",
    "4. The method of claim 1, wherein the delivery catheter is positioned to provide access to the patient's heart chamber by one of the group of delivery techniques consisting of: transapical; transfemoral; transatrial; and transseptal.",
    "5. The method of claim 4, wherein the junction between the two struts is located at a lower end of the stent."
  ],
  "description_text": "BRIEF DESCRIPTION OF THE SEVERAL VIEWS OF THE DRAWINGS (1) FIG. 1 illustrates a perspective view of a distal end of one embodiment of the present invention; (2) FIG. 2 illustrates a perspective view of one embodiment of the present invention; and (3) FIG. 3 illustrates a side, cutaway view of a proximal end of one embodiment of the present invention. DETAILED DESCRIPTION OF THE INVENTION (4)…",
  "prior_art_citations": [
    "4878906",
    "5843090",
    "2006/0184226",
    "2007/0233223",
    "2009/0099640"
  ],
  "legal_status": "Granted",
  "examiners": {
    "primary": "Scherbel; Todd J",
    "assistant": null
  },
  "attorney_or_firm": "Barnes & Thornburg LLP",
  "term_of_patent_grant": null,
  "continuity_data": "us-provisional-application US 62731230 20180914",
  "url": "https://ppubs.uspto.gov/pubwebapp/static/pages/ppubsbasic.html?num=11000000",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "USPTO Patent Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/uspto/patent-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "US-11000000-B2"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
