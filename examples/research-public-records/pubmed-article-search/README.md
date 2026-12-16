# PubMed Article Search API: Python example

Search PubMed by keyword and get matching biomedical articles with titles, authors, journal, publication date, abstract, keywords, publication types, DOI and free full-text links.

A working Python example for the DataGuru **PubMed Article Search API**, a PubMed scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pubmed-article-search/
- Documentation: https://dataguru.cc/documentation/pubmed-article-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pubmed/articles/search`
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
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords or a PubMed query, e.g. "crispr gene therapy" or "covid-19[ti] AND vaccine". |
| `sort` | string | no | Result order - relevance (best match first) or date (newest first). Default: `relevance`. |
| `year_from` | integer | no | Only return articles published in or after this year, e.g. 2020. |
| `year_to` | integer | no | Only return articles published in or before this year, e.g. 2024. |

## Response

Top-level fields: `query`, `query_translation`, `sort`, `page`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "crispr gene therapy",
  "query_translation": "(\"clustered regularly interspaced short palindromic repeats\"[MeSH Terms] OR (\"clustered\"[All Fields] AND \"regularly\"[All Fields] AND \"interspaced\"[All Fields] AND \"short\"[All Fields] AND \"palindromic\"[All Fields] AND \"repeats\"[All Fields]) OR \"clustered regularly interspaced short palindromic repeats\"[All Fields] OR \"crispr\"[All Fields] OR \"crisprs\"[All Fields]) AND (\"genetic therapy\"[MeSH Terms]…",
  "sort": "relevance",
  "page": 1,
  "total_results": 11256,
  "returned_results": 20,
  "results": [
    {
      "pmid": "30697727",
      "title": "CRISPR/Cas9 technology as a potent molecular tool for gene therapy.",
      "abstract": "Clustered regularly interspaced short palindromic repeats/CRISPR-associated nuclease 9 (CRISPR-Cas9) is an RNA-guided gene editing tool which offers several advantageous characteristics in comparison with the conventional methods (e.g., zinc finger nucleases and transcription activator-like effector nucleases) such as cost-effectiveness, flexibility, and being easy-to-use. Despite some…",
      "authors": [
        "Ansar Karimian",
        "Khalil Azizian",
        "Hadi Parsian",
        "Sona Rafieian",
        "Vahid Shafiei-Irannejad"
      ],
      "journal": "Journal of cellular physiology",
      "volume": "234",
      "issue": "8",
      "pages": "12267-12277",
      "pub_date": "2019 Aug",
      "pub_date_iso": "2019-08",
      "year": 2019,
      "doi": "10.1002/jcp.27972",
      "pmcid": "PMC13484547",
      "publication_types": [
        "Journal Article",
        "Research Support, Non-U.S. Gov't",
        "Review"
      ],
      "language": [
        "eng"
      ],
      "keywords": [
        "CRISPR-Cas9",
        "cancer treatment",
        "gene therapy",
        "genome editing"
      ],
      "url": "https://pubmed.ncbi.nlm.nih.gov/30697727/",
      "doi_url": "https://doi.org/10.1002/jcp.27972",
      "pmc_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC13484547/",
      "journal_abbreviation": "J Cell Physiol"
    },
    {
      "pmid": "41366257",
      "title": "Personalized CRISPR knock-in cytokine gene therapy to remodel the tumor microenvironment and enhance CAR T cell therapy in solid tumors.",
      "abstract": "The immunosuppressive tumour microenvironment (TME) remains a central barrier to effective immunotherapy in solid tumours. We present a gene-therapeutic strategy that enables localized remodelling of the TME via tumour-intrinsic cytokine expression. Central to this approach is CancerPAM, a multi-omics bioinformatics pipeline that identifies and ranks patient-specific, tumour-exclusive CRISPR-Cas9…",
      "authors": [
        "Michael Launspach",
        "Julia Macos",
        "Shoaib Afzal",
        "Janik Hohmann",
        "Marc L Appis"
      ],
      "journal": "Nature communications",
      "volume": "16",
      "issue": "1",
      "pages": "10987",
      "pub_date": "2025 Dec 09",
      "pub_date_iso": "2025-12-09",
      "year": 2025,
      "doi": "10.1038/s41467-025-67328-w",
      "pmcid": "PMC12689812",
      "publication_types": [
        "Journal Article"
      ],
      "language": [
        "eng"
      ],
      "keywords": [],
      "url": "https://pubmed.ncbi.nlm.nih.gov/41366257/",
      "doi_url": "https://doi.org/10.1038/s41467-025-67328-w",
      "pmc_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12689812/",
      "journal_abbreviation": "Nat Commun"
    },
    {
      "pmid": "40963013",
      "title": "CRISPR activation for SCN2A-related neurodevelopmental disorders.",
      "abstract": "Most neurodevelopmental disorders with single gene diagnoses act via haploinsufficiency, in which only one of the two gene copies is functional1. SCN2A haploinsufficiency is one of the most frequent causes of neurodevelopmental disorder, often presenting with autism spectrum disorder, intellectual disability and, in a subset of children, refractory epilepsy2. Here, using SCN2A haploinsufficiency…",
      "authors": [
        "Serena Tamura",
        "Andrew D Nelson",
        "Perry W E Spratt",
        "Elizabeth C Hamada",
        "Xujia Zhou"
      ],
      "journal": "Nature",
      "volume": "646",
      "issue": "8086",
      "pages": "983-991",
      "pub_date": "2025 Oct",
      "pub_date_iso": "2025-10",
      "year": 2025,
      "doi": "10.1038/s41586-025-09522-w",
      "pmcid": "PMC12581945",
      "publication_types": [
        "Journal Article",
        "Research Support, N.I.H., Extramural",
        "Research Support, Non-U.S. Gov't"
      ],
      "language": [
        "eng"
      ],
      "keywords": [],
      "url": "https://pubmed.ncbi.nlm.nih.gov/40963013/",
      "doi_url": "https://doi.org/10.1038/s41586-025-09522-w",
      "pmc_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC12581945/",
      "journal_abbreviation": "Nature"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PubMed Article Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pubmed/articles/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "crispr gene therapy"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
