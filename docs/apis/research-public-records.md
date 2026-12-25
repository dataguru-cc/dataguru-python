# Research & Public Records APIs

Python examples for DataGuru's research & public records APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Companies House Company Details API

Get a UK company's Companies House record, including status, type, registered office, incorporation date, accounts and confirmation statement dates, SIC codes, previous names, officers, persons with significant control and recent filing history.

- API page: [https://dataguru.cc/apis/companieshouse-company-details/](https://dataguru.cc/apis/companieshouse-company-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/companieshouse/companies/details`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/research-public-records/companieshouse-company-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/companieshouse-company-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "companieshouse-company-details",
            company_url="https://find-and-update.company-information.service.gov.uk/company/00002065",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `company_url` | string | yes | Companies House company URL (e.g. https://find-and-update.company-information.service.gov.uk/company/00002065) or a company number such as 00002065 or SC725848. |

## Companies House Company Search API

Search the UK Companies House register by company name or number and get matching companies with their company number, incorporation or dissolution date, registered office address and matching previous names.

- API page: [https://dataguru.cc/apis/companieshouse-company-search/](https://dataguru.cc/apis/companieshouse-company-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/companieshouse/companies/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/research-public-records/companieshouse-company-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/companieshouse-company-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "companieshouse-company-search",
            query="bp",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of companies to return (1-100). Default: `20`. |
| `query` | string | yes | Company name or number, e.g. "bp" or "00102498". |

## CourtListener Opinion Search API

Search CourtListener court opinions by keyword, court, judge, case name or filing date and get up to 20 of the newest matches with case names, courts, filing dates, text excerpts and links.

- API page: [https://dataguru.cc/apis/courtlistener-opinion-search/](https://dataguru.cc/apis/courtlistener-opinion-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/courtlistener/opinions/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/research-public-records/courtlistener-opinion-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/courtlistener-opinion-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "courtlistener-opinion-search",
            query="antitrust",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `case_name` | string | no | Only cases whose name matches this text, e.g. "microsoft". |
| `court` | string | no | Only these courts, as comma-separated CourtListener court IDs, e.g. "scotus" or "ca9,ca2". |
| `filed_after` | string | no | Only opinions filed on or after this date (YYYY-MM-DD). |
| `filed_before` | string | no | Only opinions filed on or before this date (YYYY-MM-DD). |
| `judge` | string | no | Only opinions by a judge with this name, e.g. "posner". |
| `limit` | integer | no | Maximum number of results to return (1-20, newest first). For older matches, set filed_before. Default: `20`. |
| `query` | string | yes | Search keywords, e.g. "antitrust". Supports quoted phrases and AND/OR. |
| `status` | string | no | Precedential status - published, unpublished or all. Default: `published`. |

## Google Patents Patent Details API

Get a patent's full record from its Google Patents URL or publication number, including abstract, claims, description, inventors, assignees, key dates, legal status and expiration, CPC classifications, citations, cited-by, similar documents, legal events, family and drawings.

- API page: [https://dataguru.cc/apis/googlepatents-patent-details/](https://dataguru.cc/apis/googlepatents-patent-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlepatents/patents/details`
- Price: $0.0021 per successful request ($2.10 per 1,000)
- Example: [examples/research-public-records/googlepatents-patent-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/googlepatents-patent-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "googlepatents-patent-details",
            patent_url="https://patents.google.com/patent/US5812678A/en",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `patent_url` | string | yes | Google Patents URL (e.g. https://patents.google.com/patent/US5812678A/en) or a publication number such as US5812678A. |

## Google Patents Patent Search API

Search Google Patents by keyword and get matching patents and applications with publication numbers, titles, snippets, inventors, assignees, priority, filing, grant and publication dates, PDF and drawing links, family status by country and the top assignees, inventors and CPC classes.

- API page: [https://dataguru.cc/apis/googlepatents-patent-search/](https://dataguru.cc/apis/googlepatents-patent-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlepatents/patents/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/research-public-records/googlepatents-patent-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/googlepatents-patent-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "googlepatents-patent-search",
            query="noise cancellation headphones",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `assignee` | string | no | Only return publications assigned to this company or person, e.g. "Bose Corporation". |
| `country` | string | no | Only return publications from these patent offices, e.g. US, EP, WO or CN (comma-separated for several, e.g. "US,EP"). |
| `date_from` | string | no | Only return publications with a priority date on or after this date (YYYY-MM-DD). |
| `date_to` | string | no | Only return publications with a priority date on or before this date (YYYY-MM-DD). |
| `inventor` | string | no | Only return publications naming this inventor. |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `patent_type` | string | no | Only return utility patents (patent) or design patents (design). |
| `query` | string | yes | Search keywords, e.g. "noise cancellation headphones". |
| `sort` | string | no | Result order - relevance (best match first), new (newest first) or old (oldest first). Default: `relevance`. |
| `status` | string | no | Only return granted patents (grant) or applications (application). |

## Google Scholar Article Search API

Search Google Scholar by keyword and get matching articles, books and citations with authors and their profile ids, publication venue, year, snippet, citation count, related and version links, and full-text PDF/HTML links.

- API page: [https://dataguru.cc/apis/googlescholar-article-search/](https://dataguru.cc/apis/googlescholar-article-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlescholar/articles/search`
- Price: $0.006 per successful request ($6.00 per 1,000)
- Example: [examples/research-public-records/googlescholar-article-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/googlescholar-article-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "googlescholar-article-search",
            query="attention is all you need",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of results to return (1-20). Default: `10`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords, a title or an author, e.g. "attention is all you need". |
| `year_from` | integer | no | Only return works published in or after this year, e.g. 2020. |
| `year_to` | integer | no | Only return works published in or before this year, e.g. 2024. |

## Google Scholar Author Details API

Get a researcher's Google Scholar profile, including affiliation, verified email domain, homepage, research interests, citation count, h-index and i10-index, citations per year, co-authors and publications with citation counts.

- API page: [https://dataguru.cc/apis/googlescholar-author-details/](https://dataguru.cc/apis/googlescholar-author-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlescholar/authors/details`
- Price: $0.0053 per successful request ($5.30 per 1,000)
- Example: [examples/research-public-records/googlescholar-author-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/googlescholar-author-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "googlescholar-author-details",
            author_url="https://scholar.google.com/citations?user=JicYPdAAAAAJ",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `author_url` | string | yes | Google Scholar profile URL (e.g. https://scholar.google.com/citations?user=JicYPdAAAAAJ) or the 12-character author id. |
| `limit` | integer | no | Maximum number of publications to return (1-100). Default: `20`. |
| `sort` | string | no | Publication order - cited (most cited first), year (newest first) or title. Default: `cited`. |

## Justia Lawyer Details API

Get a lawyer's Justia profile, including firm, offices, phone, website, ratings, practice areas, bar admissions, education, experience, awards, associations, languages and fees.

- API page: [https://dataguru.cc/apis/justia-lawyer-details/](https://dataguru.cc/apis/justia-lawyer-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/justia/lawyers/details`
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Example: [examples/research-public-records/justia-lawyer-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/justia-lawyer-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full Justia lawyer profile URL (e.g. https://lawyers.justia.com/lawyer/michael-eric-kraut-154028). |

## Justia Lawyer Search API

Search Justia's US lawyer directory by state, city and practice area and get up to 40 lawyers per page with firms, phone numbers, addresses, ratings, experience, practice areas and law schools.

- API page: [https://dataguru.cc/apis/justia-lawyer-search/](https://dataguru.cc/apis/justia-lawyer-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/justia/lawyers/search`
- Price: $0.0036 per successful request ($3.60 per 1,000)
- Example: [examples/research-public-records/justia-lawyer-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/justia-lawyer-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "justia-lawyer-search",
            state="CA",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `city` | string | no | City within the state, e.g. "Los Angeles". Leave empty for the whole state. |
| `limit` | integer | no | Maximum number of lawyers to return from the page (1-40). Default: `40`. |
| `page` | integer | no | Directory page number (40 lawyers per page). Default: `1`. |
| `practice_area` | string | no | Practice area, e.g. "Criminal Law", "Personal Injury", "Immigration Law" or "DUI & DWI". Leave empty for all lawyers. |
| `state` | string | yes | US state as a two-letter code or full name, e.g. "CA" or "New York". |

## OpenCorporates Company Details API

Get a company's OpenCorporates record, including number, status, type, jurisdiction, registered address, agent, industry codes, previous names, controlling and parent companies, subsidiaries, branches, control statements, trademarks, gazette notices and similarly named companies.

- API page: [https://dataguru.cc/apis/opencorporates-company-details/](https://dataguru.cc/apis/opencorporates-company-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/opencorporates/companies/details`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/research-public-records/opencorporates-company-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/opencorporates-company-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "opencorporates-company-details",
            company_url="https://opencorporates.com/companies/gb/00002065",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `company_url` | string | yes | Full OpenCorporates company URL (e.g. https://opencorporates.com/companies/gb/00002065). |

## PACER Docket Details API

Get a US federal court docket from PACER records in the free RECAP archive, with case name, docket number, court and the 30 most recent docket entries, their filing dates, docket text and document links.

- API page: [https://dataguru.cc/apis/pacer-docket-details/](https://dataguru.cc/apis/pacer-docket-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/pacer/dockets/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/research-public-records/pacer-docket-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/pacer-docket-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "pacer-docket-details",
            docket_url="https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `docket_url` | string | yes | RECAP docket URL from PACER Docket Search (e.g. https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/) or its numeric docket ID. |

## PACER Docket Search API

Search US federal court filings from PACER records in the free RECAP archive by keyword, court, case name, docket number, party or filing date and get up to 20 of the newest matching documents with case names, courts, filing dates, text excerpts and docket links.

- API page: [https://dataguru.cc/apis/pacer-docket-search/](https://dataguru.cc/apis/pacer-docket-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/pacer/dockets/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/research-public-records/pacer-docket-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/pacer-docket-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "pacer-docket-search",
            query="motion to dismiss",
            limit=5,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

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

## PubMed Article Details API

Get a PubMed article's full record, including abstract sections, authors with affiliations and ORCID iDs, journal details, MeSH terms, keywords, chemicals, grants, references, citing articles, DOI and free full-text links.

- API page: [https://dataguru.cc/apis/pubmed-article-details/](https://dataguru.cc/apis/pubmed-article-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/pubmed/articles/details`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/research-public-records/pubmed-article-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/pubmed-article-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "pubmed-article-details",
            article_url="https://pubmed.ncbi.nlm.nih.gov/31452104/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `article_url` | string | yes | PubMed article URL (e.g. https://pubmed.ncbi.nlm.nih.gov/31452104/) or the numeric PMID. |

## PubMed Article Search API

Search PubMed by keyword and get matching biomedical articles with titles, authors, journal, publication date, abstract, keywords, publication types, DOI and free full-text links.

- API page: [https://dataguru.cc/apis/pubmed-article-search/](https://dataguru.cc/apis/pubmed-article-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/pubmed/articles/search`
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Example: [examples/research-public-records/pubmed-article-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/pubmed-article-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "pubmed-article-search",
            query="crispr gene therapy",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords or a PubMed query, e.g. "crispr gene therapy" or "covid-19[ti] AND vaccine". |
| `sort` | string | no | Result order - relevance (best match first) or date (newest first). Default: `relevance`. |
| `year_from` | integer | no | Only return articles published in or after this year, e.g. 2020. |
| `year_to` | integer | no | Only return articles published in or before this year, e.g. 2024. |

## USPTO Patent & Trademark Search API

Search USPTO patents (PPUBS) and/or trademark records (TTABVUE/TSDR raw HTML) by keyword, owner, or serial/patent number.

- API page: [https://dataguru.cc/apis/uspto-search/](https://dataguru.cc/apis/uspto-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/research-public-records/uspto-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/uspto-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "uspto-search",
            query="nike",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum results per record type Default: `25`. |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | Search query, BRS expression (e.g. Apple.as.), brand name, or patent/serial number |
| `record_type` | string | no | Record scope to search (all, patent, or trademark) Default: `all`. |
| `sort` | string | no | Patent sort order, score desc (relevance, default) or date_publ desc (newest first) |

## USPTO Patent Details API

Extract full patent metadata, abstract, claims, description, classifications, and prior art citations from USPTO PPUBS.

- API page: [https://dataguru.cc/apis/uspto-patent-details/](https://dataguru.cc/apis/uspto-patent-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/patent-details`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/research-public-records/uspto-patent-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/uspto-patent-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "uspto-patent-details",
            target="US-11000000-B2",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Patent publication number, application number, or PPUBS URL (e.g. US-11000000-B2, 16/568903) |

## USPTO Trademark Details API

Extract full trademark status, owner, goods & services classes, prosecution history, and file-wrapper documents from USPTO TSDR.

- API page: [https://dataguru.cc/apis/uspto-trademark-details/](https://dataguru.cc/apis/uspto-trademark-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/uspto/trademark-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/research-public-records/uspto-trademark-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/uspto-trademark-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "uspto-trademark-details",
            target="sn88888888",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `include_documents` | boolean | no | Include trademark file-wrapper document list from TSDR docsview Default: `True`. |
| `target` | string | yes | Trademark serial number, registration number, or TSDR URL (e.g. sn88888888, rn6865381) |

## WIPO Law Details API

Extract full IP legislation, treaty, or judicial decision metadata and PDF links from WIPO Lex.

- API page: [https://dataguru.cc/apis/wipo-law-details/](https://dataguru.cc/apis/wipo-law-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/law-details`
- Price: $0.0015 per successful request ($1.50 per 1,000)
- Example: [examples/research-public-records/wipo-law-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/wipo-law-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "wipo-law-details",
            target="https://www.wipo.int/wipolex/en/legislation/details/11262",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `record_type` | string | no | Record type when passing a bare ID (legislation, treaty, judgment, or auto) Default: `auto`. |
| `target` | string | yes | WIPO Lex record ID or full detail URL (e.g. 11262, https://www.wipo.int/wipolex/en/legislation/details/11262) |

## WIPO Trademark & IP Law Search API

Search WIPO Madrid Monitor international trademarks and WIPO Lex IP legislation, treaties, and judgments by keyword or registration number.

- API page: [https://dataguru.cc/apis/wipo-search/](https://dataguru.cc/apis/wipo-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/search`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Example: [examples/research-public-records/wipo-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/wipo-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "wipo-search",
            query="copyright",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum results per record type Default: `25`. |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | Brand name, IRN, Madrid field expression (e.g. BRAND:nike), or legal keyword |
| `record_type` | string | no | Record scope to search (all, trademark, legislation, treaty, or judgment) Default: `all`. |
| `sort` | string | no | Madrid Monitor sort order (e.g. score desc) Default: `score desc`. |

## WIPO Trademark Details API

Extract international trademark registration details, designated countries, classes, and real-time transaction history from WIPO Madrid Monitor.

- API page: [https://dataguru.cc/apis/wipo-trademark-details/](https://dataguru.cc/apis/wipo-trademark-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/trademark-details`
- Price: $0.0018 per successful request ($1.80 per 1,000)
- Example: [examples/research-public-records/wipo-trademark-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/wipo-trademark-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "wipo-trademark-details",
            target="652471",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `include_history` | boolean | no | Include real-time transaction history from Madrid Monitor Default: `True`. |
| `target` | string | yes | Madrid International Registration Number (IRN), document ID, or Madrid Monitor URL (e.g. 652471, ROM.0652471) |

## arXiv Paper Details API

Get an arXiv paper's full record, including abstract, authors, subjects, submission and revision dates, version history, comments, journal reference, DOI, license and PDF, HTML and source links.

- API page: [https://dataguru.cc/apis/arxiv-paper-details/](https://dataguru.cc/apis/arxiv-paper-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/arxiv/papers/details`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/research-public-records/arxiv-paper-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/arxiv-paper-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "arxiv-paper-details",
            paper_url="https://arxiv.org/abs/1706.03762",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `paper_url` | string | yes | arXiv paper URL (e.g. https://arxiv.org/abs/1706.03762 or a /pdf/ link) or an arXiv id such as 1706.03762 or hep-th/9901001. |

## arXiv Paper Search API

Search arXiv by keyword and get matching preprints with titles, authors, abstracts, categories, submission and update dates, journal references, DOIs and PDF links.

- API page: [https://dataguru.cc/apis/arxiv-paper-search/](https://dataguru.cc/apis/arxiv-paper-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/arxiv/papers/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Example: [examples/research-public-records/arxiv-paper-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/research-public-records/arxiv-paper-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "arxiv-paper-search",
            query="attention transformer",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | no | Only return papers in this arXiv category, e.g. cs.CL, math.CO, hep-th or astro-ph.GA. |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "attention transformer", or an arXiv query such as "ti:transformer AND au:vaswani". |
| `sort` | string | no | Result order - relevance (best match first), date (newest submissions first) or updated (most recently revised first). Default: `relevance`. |
