# OpenCorporates Company Details API: Python example

Get a company's OpenCorporates record, including number, status, type, jurisdiction, registered address, agent, industry codes, previous names, controlling and parent companies, subsidiaries, branches, control statements, trademarks, gazette notices and similarly named companies.

A working Python example for the DataGuru **OpenCorporates Company Details API**, a OpenCorporates scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/opencorporates-company-details/
- Documentation: https://dataguru.cc/documentation/opencorporates-company-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/opencorporates/companies/details`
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
| `company_url` | string | yes | Full OpenCorporates company URL (e.g. https://opencorporates.com/companies/gb/00002065). |

## Response

Top-level fields: `url`, `jurisdiction_code`, `company_number`, `name`, `jurisdiction`, `status`, `company_type`, `incorporation_date`, `dissolution_date`, `branch`, `registered_address`, `agent_name`, `agent_address`, `controlling_company`, `other_identifiers`, `industry_codes`, `previous_names`, `alternative_names`, `latest_accounts_date`, `annual_return_last_made_up_date`, `officers_count`, `inactive_officers_count`, `attributes`, `login_required_fields`, `summary`, `record_groups`, `data_sections`, `similarly_named_total`, `similarly_named_companies`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://opencorporates.com/companies/gb/00002065",
  "jurisdiction_code": "gb",
  "company_number": "00002065",
  "name": "LLOYDS BANK PLC",
  "jurisdiction": "United Kingdom",
  "status": "Active",
  "company_type": "Public Limited Company",
  "incorporation_date": null,
  "dissolution_date": null,
  "branch": null,
  "registered_address": {
    "lines": [
      "25 Gresham Street",
      "London",
      "EC2V 7HN",
      "United Kingdom"
    ],
    "full": "25 Gresham Street, London, EC2V 7HN, United Kingdom"
  },
  "agent_name": null,
  "agent_address": null,
  "controlling_company": {
    "name": "LLOYDS BANKING GROUP PLC",
    "url": "https://opencorporates.com/companies/gb/SC095000",
    "jurisdiction_code": "gb",
    "jurisdiction": "United Kingdom",
    "company_number": "SC095000",
    "inactive": false,
    "status_tags": [
      "active"
    ]
  },
  "other_identifiers": [
    {
      "label": "SEC CIK number: 1167831",
      "system": "SEC CIK number",
      "identifier": "1167831"
    }
  ],
  "industry_codes": [
    "64.19/1: Banks (UK SIC Classification 2007)",
    "64.19: Other monetary intermediation (European Community NACE Rev 2)",
    "6419: Other monetary intermediation (UN ISIC Rev 4)"
  ],
  "previous_names": [
    "LLOYDS TSB BANK PLC",
    "LLOYDS BANK PLC",
    "LLOYDS BANK LIMITED",
    "LLOYDS, BARNETTS AND BOSANQUETS BANK LIMITED",
    "LLOYDS BANKING COMPANY LIMITED"
  ],
  "alternative_names": [],
  "latest_accounts_date": "2025-12-31",
  "annual_return_last_made_up_date": "2016-05-09",
  "officers_count": 17,
  "inactive_officers_count": 100,
  "attributes": {
    "Company Number": "00002065",
    "Other Identifiers": "SEC CIK number: 1167831",
    "Status": "Active",
    "Incorporation Date": null,
    "Company Type": "Public Limited Company",
    "Jurisdiction": "United Kingdom",
    "Controlling Company": "LLOYDS BANKING GROUP PLC",
    "Registered Address": [
      "25 Gresham Street",
      "London",
      "EC2V 7HN",
      "United Kingdom"
    ],
    "Industry Codes": [
      "64.19/1: Banks (UK SIC Classification 2007)",
      "64.19: Other monetary intermediation (European Community NACE Rev 2)",
      "6419: Other monetary intermediation (UN ISIC Rev 4)"
    ],
    "Latest Accounts Date": "2025-12-31",
    "Annual Return Last Made Up Date": "2016-05-09",
    "Previous Names": [
      "LLOYDS TSB BANK PLC",
      "LLOYDS BANK PLC",
      "LLOYDS BANK LIMITED",
      "LLOYDS, BARNETTS AND BOSANQUETS BANK LIMITED",
      "LLOYDS BANKING COMPANY LIMITED"
    ],
    "Directors / Officers": null,
    "Inactive Directors / Officers": null
  },
  "login_required_fields": [
    "Incorporation Date",
    "Directors / Officers",
    "Inactive Directors / Officers"
  ],
  "summary": "Free and open company data on United Kingdom company LLOYDS BANK PLC (company number 00002065), 25 Gresham Street, London, EC2V 7HN",
  "record_groups": [
    {
      "id": "gazette_notice_details",
      "heading": "UK Gazette Notices",
      "summary": "18 UK Gazette Notices, showing 10 most recently added",
      "total_records": 18,
      "items": [
        {
          "title": "UK Gazette Notice",
          "description": "T S Ref: BV21912994/1/DO NOTICE OF DISCLAIMER UNDER SECTION 1013 OF THE COMPANIES ACT 2006 DISCLAIMER OF WHOLE OF THE PROPERTY 1. In this Not...",
          "date": "London Gazette, 8 August 2019",
          "url": "https://opencorporates.com/data/70925804"
        },
        {
          "title": "UK Gazette Notice",
          "description": "In the High Court of Justice Insolvency and Companies List (ChD) MANCHESTER DISTRICT REGISTRY No CR-2019-000787 of 2019 In the Matter of FUTU...",
          "date": "London Gazette, 15 October 2019",
          "url": "https://opencorporates.com/data/73107149"
        }
      ]
    },
    {
      "id": "company_addresses",
      "heading": "Company Addresses",
      "summary": null,
      "total_records": 7,
      "items": [
        {
          "title": "Incident Address",
          "description": "HQ/Gresham Street/Lloyds TSB B, Lloyds TSB Bank Plc, 60 George Street, Luton, LU1 2BB, England",
          "date": null,
          "url": "https://opencorporates.com/data/1418057"
        },
        {
          "title": "Company Address",
          "description": "25 GRESHAM STREET, LONDON, EC2V 7HN, United Kingdom",
          "date": null,
          "url": "https://opencorporates.com/data/3679915"
        }
      ]
    },
    {
      "id": "financial_transactions",
      "heading": "Financial Transactions",
      "summary": "6 payments from government totalling £88,364",
      "total_records": 6,
      "items": [
        {
          "title": null,
          "description": "£35,381 from Ministry of Defence on 2010-08-24",
          "date": null,
          "url": "https://opencorporates.com/data/1304350"
        },
        {
          "title": null,
          "description": "£16,973 from Bristol City Council on 2010-10-14",
          "date": null,
          "url": "https://opencorporates.com/data/3989396"
        }
      ]
    }
  ],
  "data_sections": [
    {
      "id": "control_statement_subject",
      "heading": "Statements of control (relating to this company)",
      "columns": [
        "Date",
        "Description",
        "Mechanisms"
      ],
      "total_records": 81,
      "see_all_url": "https://opencorporates.com/companies/gb/00002065/statements/control_statement_subject",
      "login_required": false,
      "rows": [
        {
          "values": {
            "Date": "2026-05-29",
            "Description": "LLOYDS BANK PLC (United Kingdom) controls CURVE OS HOLDING LIMITED (United Kingdom)",
            "Mechanisms": "Share Ownership, Voting Rights, Right To Appoint And Remove Directors"
          },
          "companies": [
            {
              "name": "LLOYDS BANK PLC",
              "url": "https://opencorporates.com/companies/gb/00002065",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "00002065",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            },
            {
              "name": "CURVE OS HOLDING LIMITED",
              "url": "https://opencorporates.com/companies/gb/13619916",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "13619916",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            }
          ],
          "details_url": "https://opencorporates.com/statements/2263034145"
        },
        {
          "values": {
            "Date": "2023-08-10",
            "Description": "LLOYDS BANK PLC (United Kingdom) controls DUNSTAN INVESTMENTS (UK) LIMITED (United Kingdom)",
            "Mechanisms": "Share Ownership, Voting Rights, Right To Appoint And Remove Directors"
          },
          "companies": [
            {
              "name": "LLOYDS BANK PLC",
              "url": "https://opencorporates.com/companies/gb/00002065",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "00002065",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            },
            {
              "name": "DUNSTAN INVESTMENTS (UK) LIMITED",
              "url": "https://opencorporates.com/companies/gb/05890451",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "05890451",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            }
          ],
          "details_url": "https://opencorporates.com/statements/2285432717"
        }
      ]
    },
    {
      "id": "subsidiary_relationship_subject",
      "heading": "Subsidiaries",
      "columns": [],
      "total_records": 5,
      "see_all_url": null,
      "login_required": false,
      "rows": [
        {
          "values": {
            "column_1": "HBOS PLC (United Kingdom)",
            "column_2": "historic"
          },
          "companies": [
            {
              "name": "HBOS PLC",
              "url": "https://opencorporates.com/companies/gb/SC218813",
              "jurisdiction_code": "gb",
              "jurisdiction": "United Kingdom",
              "company_number": "SC218813",
              "inactive": false,
              "status_tags": [
                "active"
              ]
            }
          ],
          "details_url": "https://opencorporates.com/statements/13051088"
        },
        {
          "values": {
            "column_1": "branch LLOYDS AMERICA SECURITIES CORPORATION (New York (US))",
            "column_2": "historic"
          },
          "companies": [
            {
              "name": "LLOYDS AMERICA SECURITIES CORPORATION",
              "url": "https://opencorporates.com/companies/us_ny/1031867",
              "jurisdiction_code": "us_ny",
              "jurisdiction": "New York (US)",
              "company_number": "1031867",
              "inactive": false,
              "status_tags": [
                "branch",
                "active"
              ]
            }
          ],
          "details_url": "https://opencorporates.com/statements/13051086"
        }
      ]
    },
    {
      "id": "trademark_registration",
      "heading": "Trademark registrations",
      "columns": [
        "Mark Text",
        "Image",
        "Register",
        "NICE classifications",
        "Registration Date"
      ],
      "total_records": 15,
      "see_all_url": "https://opencorporates.com/companies/gb/00002065/statements/trademark_registration",
      "login_required": false,
      "rows": [
        {
          "values": {
            "Mark Text": "LLOYDS BANKING GROUP",
            "Image": null,
            "Register": "United States Patent and Trademark Office",
            "NICE classifications": "9, 16, 35, 36",
            "Registration Date": "2019-12-24",
            "Expiry Date": null
          },
          "companies": [],
          "details_url": "https://opencorporates.com/statements/767646286"
        },
        {
          "values": {
            "Mark Text": "LLOYDS BANKING GROUP",
            "Image": null,
            "Register": "World Intellectual Property Organisation",
            "NICE classifications": "9, 16, 35, 36",
            "Registration Date": "2018-06-04",
            "Expiry Date": "2028-06-04"
          },
          "companies": [],
          "details_url": "https://opencorporates.com/statements/585408150"
        }
      ]
    }
  ],
  "similarly_named_total": 36,
  "similarly_named_companies": [
    {
      "name": "LLOYDS BANK PLC",
      "url": "https://opencorporates.com/companies/sg/S97FC5348G",
      "jurisdiction_code": "sg",
      "jurisdiction": "Singapore",
      "company_number": "S97FC5348G",
      "inactive": false,
      "status_tags": [
        "branch",
        "registered"
      ],
      "is_branch": true
    },
    {
      "name": "Lloyds Bank PLC",
      "url": "https://opencorporates.com/companies/be/0448315291",
      "jurisdiction_code": "be",
      "jurisdiction": "Belgium",
      "company_number": "0448315291",
      "inactive": false,
      "status_tags": [
        "branch",
        "situation_normale"
      ],
      "is_branch": true
    },
    {
      "name": "LLOYDS BANK PLC",
      "url": "https://opencorporates.com/companies/fr/838435501",
      "jurisdiction_code": "fr",
      "jurisdiction": "France",
      "company_number": "838435501",
      "inactive": false,
      "status_tags": [
        "branch",
        "actif"
      ],
      "is_branch": true
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenCorporates Company Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opencorporates/companies/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://opencorporates.com/companies/gb/00002065"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
