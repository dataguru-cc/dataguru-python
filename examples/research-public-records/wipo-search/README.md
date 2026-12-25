# WIPO Trademark & IP Law Search API: Python example

Search WIPO Madrid Monitor international trademarks and WIPO Lex IP legislation, treaties, and judgments by keyword or registration number.

A working Python example for the DataGuru **WIPO Trademark & IP Law Search API**, a WIPO scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/wipo-search/
- Documentation: https://dataguru.cc/documentation/wipo-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/search`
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
| `limit` | integer | no | Maximum results per record type Default: `25`. |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | Brand name, IRN, Madrid field expression (e.g. BRAND:nike), or legal keyword |
| `record_type` | string | no | Record scope to search (all, trademark, legislation, treaty, or judgment) Default: `all`. |
| `sort` | string | no | Madrid Monitor sort order (e.g. score desc) Default: `score desc`. |

## Response

Top-level fields: `query`, `record_type`, `page`, `limit`, `total_trademark_results`, `total_legislation_results`, `total_treaty_results`, `total_judgment_results`, `trademarks`, `legislation`, `treaties`, `judgments`, `errors`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "copyright",
  "record_type": "all",
  "page": 1,
  "limit": 25,
  "total_trademark_results": 8,
  "total_legislation_results": 1914,
  "total_treaty_results": 14,
  "total_judgment_results": 224,
  "trademarks": [
    {
      "id": "ROM.0525345",
      "international_registration_number": "525345",
      "wordmark": "COPYRIGHT",
      "status": "DEL_REN2",
      "origin_country": "DT",
      "registration_date": "1988-07-11",
      "expiration_date": "2018-07-11",
      "notification_date": "1995-02-27",
      "holders": [
        "Otto (GmbH & Co KG)"
      ],
      "holder_country": [
        "DE"
      ],
      "holder_address": [
        "Wandsbeker Str. 3-7 22179 Hamburg DE",
        "DE"
      ],
      "representatives": [],
      "representative_country": [],
      "representative_address": [],
      "nice_classes": [
        "25"
      ],
      "vienna_classes": [
        "03.07.15",
        "27.05.10",
        "27.05.17"
      ],
      "designated_countries": [
        "AT",
        "BX",
        "BY",
        "CZ",
        "DE"
      ],
      "basic_application_numbers": [],
      "basic_registration_numbers": [
        "1 098 179"
      ],
      "source": "ROM",
      "image_url": "https://www3.wipo.int/madrid/monitor/jsp/data.jsp?SOURCE=ROM&TYPE=jpg&KEY=525345.jpg",
      "url": "https://www3.wipo.int/madrid/monitor/en/#doc=ROM.0525345"
    },
    {
      "id": "ROM.0906528",
      "international_registration_number": "906528",
      "wordmark": "ANIMAL COPYRIGHT",
      "status": "DEL_CBNT",
      "origin_country": "US",
      "registration_date": "2006-08-08",
      "expiration_date": "2009-11-02",
      "notification_date": "2007-11-14",
      "holders": [
        "Animal Copyright Foundation"
      ],
      "holder_country": [
        "US"
      ],
      "holder_address": [
        "210 East 5th Street New York, NY 10003 US",
        "US"
      ],
      "representatives": [
        "Jeffrey S. Steen Carter, DeLuca, Farrell & Schmidt, LLP"
      ],
      "representative_country": [
        "US"
      ],
      "representative_address": [
        "445 Broad Hollow Road Suite 420 Melville, NY 11747 US",
        "US"
      ],
      "nice_classes": [
        "35",
        "45"
      ],
      "vienna_classes": [],
      "designated_countries": [
        "AU",
        "BX",
        "CH",
        "CN",
        "CZ"
      ],
      "basic_application_numbers": [
        "76655741"
      ],
      "basic_registration_numbers": [],
      "source": "ROM",
      "image_url": null,
      "url": "https://www3.wipo.int/madrid/monitor/en/#doc=ROM.0906528"
    },
    {
      "id": "ROM.1037670",
      "international_registration_number": "1037670",
      "wordmark": "FASTRACK The Digital Copyright Network",
      "status": "DEL_CBNT",
      "origin_country": "EM",
      "registration_date": "2009-11-21",
      "expiration_date": "2013-01-09",
      "notification_date": "2010-10-04",
      "holders": [
        "FT THE DIGITAL COPYRIGHT NETWORK SAS"
      ],
      "holder_country": [
        "FR"
      ],
      "holder_address": [
        "130, rue Cardinet F-75017 Paris FR",
        "FR"
      ],
      "representatives": [
        "CLAUDE GAILLARD"
      ],
      "representative_country": [
        "FR"
      ],
      "representative_address": [
        "130, rue Cardinet F-75017 Paris FR",
        "FR"
      ],
      "nice_classes": [
        "35",
        "38",
        "42"
      ],
      "vienna_classes": [
        "27.05.01"
      ],
      "designated_countries": [
        "AU",
        "CH",
        "JP",
        "US"
      ],
      "basic_application_numbers": [
        "003002094"
      ],
      "basic_registration_numbers": [
        "003002094"
      ],
      "source": "ROM",
      "image_url": "https://www3.wipo.int/madrid/monitor/jsp/data.jsp?SOURCE=ROM&TYPE=jpg&KEY=1037670.jpg",
      "url": "https://www3.wipo.int/madrid/monitor/en/#doc=ROM.1037670"
    }
  ],
  "legislation": [
    {
      "id": "10197",
      "jurisdiction": "Afghanistan",
      "type_of_text": "Main IP Laws",
      "year": "2008",
      "dates": "Adopted : July 21, 2008",
      "title": "Law Supporting the Rights of Authors, Composers, Artists and Researchers (Copyright Law)",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights) Enforcement of IP and Related Laws Traditional Cultural Expressions IP Regulatory Body",
      "url": "https://www.wipo.int/wipolex/en/legislation/details/10197"
    },
    {
      "id": "21599",
      "jurisdiction": "Albania",
      "type_of_text": "Main IP Laws",
      "year": "2022",
      "dates": "Published : May 11, 2022 Adopted : April 14, 2022",
      "title": "Law No. 37/2022 of April 14, 2022, on Amendments to Law No. 35/2016 on Copyright and Related Rights",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights)",
      "url": "https://www.wipo.int/wipolex/en/legislation/details/21599"
    },
    {
      "id": "21610",
      "jurisdiction": "Albania",
      "type_of_text": "Main IP Laws",
      "year": "2022",
      "dates": "Status as of : May 16, 2022 Published : April 20, 2016 Adopted : March 31, 2016",
      "title": "Law No. 35/2016 dated 31.03.2016 on Copyright and Related Rights, (amended by Law No. 37/2022 dated 14.04.2022)",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights)",
      "url": "https://www.wipo.int/wipolex/en/legislation/details/21610"
    }
  ],
  "treaties": [
    {
      "id": "16",
      "title": "WIPO Copyright Treaty",
      "associated_entity": "World Intellectual Property Organization (WIPO)",
      "date_of_adoption": "December 20, 1996",
      "entry_into_force": "March 6, 2002",
      "url": "https://www.wipo.int/wipolex/en/treaties/details/16"
    },
    {
      "id": "398",
      "title": "Buenos Aires Convention on Literary and Artistic Copyright",
      "associated_entity": "Argentina",
      "date_of_adoption": "August 11, 1910",
      "entry_into_force": "August 1, 1911",
      "url": "https://www.wipo.int/wipolex/en/treaties/details/398"
    },
    {
      "id": "929",
      "title": "Agreement on Cooperation in Organization of Interstate Exchange of Information and Establishment of National Databases on Copyright and Related Rights",
      "associated_entity": "Commonwealth of Independent States (CIS)",
      "date_of_adoption": "November 20, 2009",
      "entry_into_force": "October 16, 2010",
      "url": "https://www.wipo.int/wipolex/en/treaties/details/929"
    }
  ],
  "judgments": [
    {
      "id": "1564",
      "jurisdiction": "2022 WIPO Intellectual Property Judges Forum",
      "judgment_date": "June 1, 2022",
      "issuing_authority": "Supreme Court of Judicature of Jamaica",
      "citation": "Session 8: Supreme Court of Jamaica [2022]: Cabel Stephenson v Doreen Hibbert, Cressida Rattigan and Leba Thomas, Case No. JMSC Civ. 65",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights)",
      "wipolex_no": "22FORUM040-j",
      "url": "https://www.wipo.int/wipolex/en/judgments/details/1564"
    },
    {
      "id": "1563",
      "jurisdiction": "2022 WIPO Intellectual Property Judges Forum",
      "judgment_date": "March 26, 2021",
      "issuing_authority": "Court of Appeal of England and Wales",
      "citation": "Session 6: Court of Appeal, United Kingdom [2021]: TuneIn Inc v Warner Music UK Ltd and Anor [2021] EWCA Civ 441",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights) Enforcement of IP and Related Laws",
      "wipolex_no": "22FORUM039-j",
      "url": "https://www.wipo.int/wipolex/en/judgments/details/1563"
    },
    {
      "id": "1540",
      "jurisdiction": "2022 WIPO Intellectual Property Judges Forum",
      "judgment_date": "December 24, 2019",
      "issuing_authority": "Nanshan District People’s Court",
      "citation": "Session 3: Nanshan District People’s Court, Shenzhen, Guangdong, China [2019]: Shenzhen Tencent v. Shanghai Yingxun, Case No. Y0305MC No. 14010",
      "subject_matter": "Copyright and Related Rights (Neighboring Rights)",
      "wipolex_no": "22FORUM016-j",
      "url": "https://www.wipo.int/wipolex/en/judgments/details/1540"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "WIPO Trademark & IP Law Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wipo/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "copyright"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
