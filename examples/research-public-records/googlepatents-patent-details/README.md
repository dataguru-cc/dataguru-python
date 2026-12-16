# Google Patents Patent Details API: Python example

Get a patent's full record from its Google Patents URL or publication number, including abstract, claims, description, inventors, assignees, key dates, legal status and expiration, CPC classifications, citations, cited-by, similar documents, legal events, family and drawings.

A working Python example for the DataGuru **Google Patents Patent Details API**, a Google Patents scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/googlepatents-patent-details/
- Documentation: https://dataguru.cc/documentation/googlepatents-patent-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlepatents/patents/details`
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
| `patent_url` | string | yes | Google Patents URL (e.g. https://patents.google.com/patent/US5812678A/en) or a publication number such as US5812678A. |

## Response

Top-level fields: `publication_number`, `title`, `url`, `country_code`, `country_name`, `kind_code`, `publication_type`, `application_number`, `inventors`, `original_assignees`, `current_assignees`, `priority_date`, `filing_date`, `publication_date`, `grant_date`, `expiration_date`, `legal_status`, `translated_from`, `abstract`, `claims_count`, `claims`, `description`, `prior_art_keywords`, `prior_art_date`, `classifications`, `landscapes`, `pdf_url`, `images`, `external_links`, `events`, `citations`, `cited_by`, `non_patent_citations`, `similar_documents`, `legal_events`, `family`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "publication_number": "US5812678A",
  "title": "Auscultation augmentation device",
  "url": "https://patents.google.com/patent/US5812678A/en",
  "country_code": "US",
  "country_name": "United States",
  "kind_code": "A",
  "publication_type": "Patent",
  "application_number": "US08/606,567",
  "inventors": [
    "Stanley J. Scalise",
    "Adele Scalise Rainone",
    "Dennis W. Davis"
  ],
  "original_assignees": [
    "Individual"
  ],
  "current_assignees": [
    "Individual"
  ],
  "priority_date": "1996-02-26",
  "filing_date": "1996-02-26",
  "publication_date": "1998-09-22",
  "grant_date": "1998-09-22",
  "expiration_date": "2016-02-26",
  "legal_status": "Expired - Fee Related",
  "translated_from": null,
  "abstract": "A noise-canceling biological sound monitoring system provides electronic noise cancellation at the pickup head by using a primary transducer to sense anatomy sounds and a secondary sensor as a noise monitor. The system philosophy emphasizes the capability to provide the medical practitioner with an improved signal-to-noise ratio while at the same time maintaining the character of the sound to…",
  "claims_count": 26,
  "claims": [
    {
      "number": 2,
      "text": "2. A system as claimed in claim 1, wherein said means for delivering output of said processing system to said sound transducer is an electrical connection.",
      "dependent": true,
      "depends_on": [
        1
      ]
    },
    {
      "number": 3,
      "text": "3. A system as claimed in claim 2, wherein said processing system provides an audio output for the purpose of recording sounds and an audio input for the replay of recorded sounds through said sound transducer.",
      "dependent": true,
      "depends_on": [
        2
      ]
    },
    {
      "number": 4,
      "text": "4. A system as claimed in claim 2, wherein said processing system provides an audio output, said audio output connected to transmitting means for transmission of said audio to remote recording means.",
      "dependent": true,
      "depends_on": [
        2
      ]
    }
  ],
  "description": "BACKGROUND\n1. Field of the Invention\nThis invention relates to stethoscopes in general and in particular to stethoscope aids including electronic amplification circuitry. More specifically, this invention relates to improved electronic stethoscope aids having robust noise cancellation and high fidelity signal amplification.\n2. Description of the Prior Art\nDuring the course of using a stethoscope…",
  "prior_art_keywords": [
    "noise",
    "sounds",
    "sound",
    "receiving",
    "anatomy"
  ],
  "prior_art_date": "1996-02-26",
  "classifications": [
    {
      "code": "A61B7/003",
      "description": "Detecting lung or respiration noise",
      "is_first": true,
      "hierarchy": [
        {
          "code": "A",
          "description": "HUMAN NECESSITIES"
        },
        {
          "code": "A61",
          "description": "MEDICAL OR VETERINARY SCIENCE; HYGIENE"
        }
      ]
    }
  ],
  "landscapes": [
    "Health & Medical Sciences",
    "Life Sciences & Earth Sciences",
    "Medical Informatics",
    "Engineering & Computer Science",
    "Biomedical Technology"
  ],
  "pdf_url": "https://patentimages.storage.googleapis.com/19/b9/38/955201456ac0f1/US5812678.pdf",
  "images": [
    {
      "thumbnail_url": "https://patentimages.storage.googleapis.com/fb/51/b4/3e906f30282656/US5812678-drawings-page-2.png",
      "full_url": "https://patentimages.storage.googleapis.com/89/2f/42/db2c0e9e1d0209/US5812678-drawings-page-2.png"
    },
    {
      "thumbnail_url": "https://patentimages.storage.googleapis.com/8b/cd/c4/76b9e5f8473aa2/US5812678-drawings-page-3.png",
      "full_url": "https://patentimages.storage.googleapis.com/50/e4/56/1ec47594044c8a/US5812678-drawings-page-3.png"
    },
    {
      "thumbnail_url": "https://patentimages.storage.googleapis.com/d5/0a/29/a4c7957594bc35/US5812678-drawings-page-4.png",
      "full_url": "https://patentimages.storage.googleapis.com/dc/73/9c/805221ccb41bfd/US5812678-drawings-page-4.png"
    }
  ],
  "external_links": [
    {
      "name": "USPTO",
      "url": "https://patft.uspto.gov/netacgi/nph-Parser?Sect1=PTO1&Sect2=HITOFF&p=1&u=/netahtml/PTO/srchnum.html&r=1&f=G&l=50&d=PALL&s1=5812678.PN."
    },
    {
      "name": "USPTO PatentCenter",
      "url": "https://patentcenter.uspto.gov/applications/08606567"
    },
    {
      "name": "USPTO Assignment",
      "url": "https://assignment.uspto.gov/patent/index.html#/patent/search/resultFilter?searchInput=5812678"
    }
  ],
  "events": [
    {
      "date": "1996-02-26",
      "title": "Application filed by Individual",
      "type": "filed",
      "critical": true,
      "current": false
    },
    {
      "date": "1996-02-26",
      "title": "Priority to US08/606,567",
      "type": "priority",
      "critical": true,
      "current": false
    },
    {
      "date": "1998-09-22",
      "title": "Application granted",
      "type": "granted",
      "critical": true,
      "current": false
    }
  ],
  "citations": [
    {
      "publication_number": "US4248241A",
      "url": "https://patents.google.com/patent/US4248241A/en",
      "examiner_cited": true,
      "priority_date": "1979-08-17",
      "publication_date": "1981-02-03",
      "assignee": "Tacchi Ernest J",
      "title": "Patient monitoring apparatus"
    },
    {
      "publication_number": "US4981139A",
      "url": "https://patents.google.com/patent/US4981139A/en",
      "examiner_cited": true,
      "priority_date": "1983-08-11",
      "publication_date": "1991-01-01",
      "assignee": "Pfohl Robert L",
      "title": "Vital signs monitoring and communication system"
    },
    {
      "publication_number": "US4847903A",
      "url": "https://patents.google.com/patent/US4847903A/en",
      "examiner_cited": true,
      "priority_date": "1987-05-22",
      "publication_date": "1989-07-11",
      "assignee": "Recoton Corporation",
      "title": "Wireless remote speaker system"
    }
  ],
  "cited_by": [
    {
      "publication_number": "US6324289B2",
      "url": "https://patents.google.com/patent/US6324289B2/en",
      "examiner_cited": true,
      "priority_date": "1995-11-16",
      "publication_date": "2001-11-27",
      "assignee": "Meditron A/S",
      "title": "Pick-up head for an electronic stethoscope"
    },
    {
      "publication_number": "US5909495A",
      "url": "https://patents.google.com/patent/US5909495A/en",
      "examiner_cited": true,
      "priority_date": "1996-11-05",
      "publication_date": "1999-06-01",
      "assignee": "Andrea Electronics Corporation",
      "title": "Noise canceling improvement to stethoscope"
    },
    {
      "publication_number": "US6198830B1",
      "url": "https://patents.google.com/patent/US6198830B1/en",
      "examiner_cited": true,
      "priority_date": "1997-01-29",
      "publication_date": "2001-03-06",
      "assignee": "Siemens Audiologische Technik Gmbh",
      "title": "Method and circuit for the amplification of input signals of a hearing aid"
    }
  ],
  "non_patent_citations": [],
  "similar_documents": [
    {
      "publication_number": "US5003605A",
      "is_patent": true,
      "url": "https://patents.google.com/patent/US5003605A/en",
      "publication_date": "1991-03-26",
      "title": "Electronically augmented stethoscope with timing sound"
    },
    {
      "publication_number": "US10980507B2",
      "is_patent": true,
      "url": "https://patents.google.com/patent/US10980507B2/en",
      "publication_date": "2021-04-20",
      "title": "Physiological acoustic monitoring system"
    },
    {
      "publication_number": "US4770189A",
      "is_patent": true,
      "url": "https://patents.google.com/patent/US4770189A/en",
      "publication_date": "1988-09-13",
      "title": "Real time multitask electronic stethoscopy system"
    }
  ],
  "legal_events": [
    {
      "date": "2002-10-23",
      "code": "LAPS",
      "title": "Lapse for failure to pay maintenance fees",
      "description": "Free format text: PATENT EXPIRED FOR FAILURE TO PAY MAINTENANCE FEES (ORIGINAL EVENT CODE: EXP.); ENTITY STATUS OF PATENT OWNER: SMALL ENTITY"
    },
    {
      "date": "2002-10-23",
      "code": "STCH",
      "title": "Information on status: patent discontinuation",
      "description": "Free format text: PATENT EXPIRED DUE TO NONPAYMENT OF MAINTENANCE FEES UNDER 37 CFR 1.362"
    },
    {
      "date": "2002-11-19",
      "code": "FP",
      "title": "Lapsed due to failure to pay maintenance fee",
      "description": "Effective date: 20020922"
    }
  ],
  "family": {
    "family_id": "24428494",
    "applications": [
      {
        "application_number": "US08/606,567",
        "legal_status": "Expired - Fee Related",
        "representative_publication": "US5812678A",
        "priority_date": "1996-02-26",
        "filing_date": "1996-02-26",
        "title": "Auscultation augmentation device"
      }
    ],
    "country_status": [
      {
        "country_code": "US",
        "count": 1,
        "publications": [
          "US5812678A"
        ]
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Patents Patent Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlepatents/patents/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"patent_url": "https://patents.google.com/patent/US5812678A/en"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
