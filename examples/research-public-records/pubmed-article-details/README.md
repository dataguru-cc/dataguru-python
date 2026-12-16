# PubMed Article Details API: Python example

Get a PubMed article's full record, including abstract sections, authors with affiliations and ORCID iDs, journal details, MeSH terms, keywords, chemicals, grants, references, citing articles, DOI and free full-text links.

A working Python example for the DataGuru **PubMed Article Details API**, a PubMed scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pubmed-article-details/
- Documentation: https://dataguru.cc/documentation/pubmed-article-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pubmed/articles/details`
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
| `article_url` | string | yes | PubMed article URL (e.g. https://pubmed.ncbi.nlm.nih.gov/31452104/) or the numeric PMID. |

## Response

Top-level fields: `pmid`, `title`, `abstract`, `abstract_sections`, `copyright`, `authors`, `journal`, `volume`, `issue`, `pages`, `pub_date`, `pub_date_iso`, `year`, `electronic_pub_date`, `doi`, `pmcid`, `pii`, `publication_types`, `language`, `keywords`, `mesh_terms`, `chemicals`, `grants`, `publication_status`, `history`, `references`, `references_count`, `cited_by_count`, `cited_by`, `url`, `doi_url`, `pmc_url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "pmid": "33301246",
  "title": "Safety and Efficacy of the BNT162b2 mRNA Covid-19 Vaccine.",
  "abstract": "BACKGROUND: Severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2) infection and the resulting coronavirus disease 2019 (Covid-19) have afflicted tens of millions of people in a worldwide pandemic. Safe and effective vaccines are needed urgently.\nMETHODS: In an ongoing multinational, placebo-controlled, observer-blinded, pivotal efficacy trial, we randomly assigned persons 16 years of age…",
  "abstract_sections": [
    {
      "label": "BACKGROUND",
      "text": "Severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2) infection and the resulting coronavirus disease 2019 (Covid-19) have afflicted tens of millions of people in a worldwide pandemic. Safe and effective vaccines are needed urgently."
    },
    {
      "label": "METHODS",
      "text": "In an ongoing multinational, placebo-controlled, observer-blinded, pivotal efficacy trial, we randomly assigned persons 16 years of age or older in a 1:1 ratio to receive two doses, 21 days apart, of either placebo or the BNT162b2 vaccine candidate (30 μg per dose). BNT162b2 is a lipid nanoparticle-formulated, nucleoside-modified RNA vaccine that encodes a prefusion stabilized, membrane-anchored…"
    },
    {
      "label": "RESULTS",
      "text": "A total of 43,548 participants underwent randomization, of whom 43,448 received injections: 21,720 with BNT162b2 and 21,728 with placebo. There were 8 cases of Covid-19 with onset at least 7 days after the second dose among participants assigned to receive BNT162b2 and 162 cases among those assigned to placebo; BNT162b2 was 95% effective in preventing Covid-19 (95% credible interval, 90.3 to…"
    }
  ],
  "copyright": "Copyright © 2020 Massachusetts Medical Society.",
  "authors": [
    {
      "name": "Fernando P Polack",
      "last_name": "Polack",
      "fore_name": "Fernando P",
      "initials": "FP",
      "suffix": "",
      "is_collective": false,
      "affiliations": [
        "From Fundacion INFANT (F.P.P.) and iTrials-Hospital Militar Central (G.P.M.), Buenos Aires; State University of New York, Upstate Medical University, Syracuse (S.J.T.), and Vaccine Research and Development, Pfizer, Pearl River (J.A., A.G., K.A.S., K.K., W.V.K., D.C., P.R.D., K.U.J., W.C.G.) - both in New York; Vaccine Research and Development, Pfizer, Hurley, United Kingdom (N.K., S.L., R.B.)…"
      ],
      "orcid": ""
    },
    {
      "name": "Stephen J Thomas",
      "last_name": "Thomas",
      "fore_name": "Stephen J",
      "initials": "SJ",
      "suffix": "",
      "is_collective": false,
      "affiliations": [
        "From Fundacion INFANT (F.P.P.) and iTrials-Hospital Militar Central (G.P.M.), Buenos Aires; State University of New York, Upstate Medical University, Syracuse (S.J.T.), and Vaccine Research and Development, Pfizer, Pearl River (J.A., A.G., K.A.S., K.K., W.V.K., D.C., P.R.D., K.U.J., W.C.G.) - both in New York; Vaccine Research and Development, Pfizer, Hurley, United Kingdom (N.K., S.L., R.B.)…"
      ],
      "orcid": ""
    },
    {
      "name": "Robert W Frenck Jr",
      "last_name": "Frenck",
      "fore_name": "Robert W",
      "initials": "RW",
      "suffix": "Jr",
      "is_collective": false,
      "affiliations": [
        "From Fundacion INFANT (F.P.P.) and iTrials-Hospital Militar Central (G.P.M.), Buenos Aires; State University of New York, Upstate Medical University, Syracuse (S.J.T.), and Vaccine Research and Development, Pfizer, Pearl River (J.A., A.G., K.A.S., K.K., W.V.K., D.C., P.R.D., K.U.J., W.C.G.) - both in New York; Vaccine Research and Development, Pfizer, Hurley, United Kingdom (N.K., S.L., R.B.)…"
      ],
      "orcid": ""
    }
  ],
  "journal": {
    "title": "The New England journal of medicine",
    "iso_abbreviation": "N Engl J Med",
    "medline_abbreviation": "N Engl J Med",
    "issn_print": "",
    "issn_electronic": "1533-4406",
    "country": "United States",
    "nlm_id": "0255562"
  },
  "volume": "383",
  "issue": "27",
  "pages": "2603-2615",
  "pub_date": "2020 Dec 31",
  "pub_date_iso": "2020-12-31",
  "year": 2020,
  "electronic_pub_date": "2020-12-10",
  "doi": "10.1056/NEJMoa2034577",
  "pmcid": "PMC7745181",
  "pii": "NEJMoa2034577",
  "publication_types": [
    "Clinical Trial, Phase II",
    "Clinical Trial, Phase III",
    "Journal Article",
    "Multicenter Study",
    "Randomized Controlled Trial"
  ],
  "language": [
    "eng"
  ],
  "keywords": [],
  "mesh_terms": [
    {
      "descriptor": "COVID-19",
      "ui": "D000086382",
      "major_topic": true,
      "qualifiers": [
        "immunology",
        "prevention & control"
      ]
    },
    {
      "descriptor": "COVID-19 Vaccines",
      "ui": "D000086663",
      "major_topic": true,
      "qualifiers": [
        "administration & dosage",
        "adverse effects",
        "immunology"
      ]
    },
    {
      "descriptor": "Fatigue",
      "ui": "D005221",
      "major_topic": false,
      "qualifiers": [
        "etiology"
      ]
    }
  ],
  "chemicals": [
    "BNT162 Vaccine",
    "COVID-19 Vaccines",
    "Vaccines, Synthetic",
    "mRNA Vaccines"
  ],
  "grants": [],
  "publication_status": "ppublish",
  "history": {
    "pubmed": "2020-12-11",
    "medline": "2021-01-13",
    "entrez": "2020-12-10",
    "pmc-release": "2020-12-17"
  },
  "references": [
    {
      "citation": "Walsh EE, Frenck RW Jr, Falsey AR, et al. Safety and immunogenicity of two RNA-based Covid-19 vaccine candidates. N Engl J Med. DOI: 10.1056/NEJMoa2027906.",
      "pmid": "33053279",
      "doi": "10.1056/NEJMoa2027906",
      "pmcid": "PMC7583697"
    },
    {
      "citation": "Pardi N, Tuyishime S, Muramatsu H, et al. Expression kinetics of nucleoside-modified mRNA delivered in lipid nanoparticles to mice by various routes. J Control Release 2015;217:345-351.",
      "pmid": "26264835",
      "doi": "",
      "pmcid": "PMC4624045"
    },
    {
      "citation": "Karikó K, Muramatsu H, Welsh FA, et al. Incorporation of pseudouridine into mRNA yields superior nonimmunogenic vector with increased translational capacity and biological stability. Mol Ther 2008;16:1833-1840.",
      "pmid": "18797453",
      "doi": "",
      "pmcid": "PMC2775451"
    }
  ],
  "url": "https://pubmed.ncbi.nlm.nih.gov/33301246/",
  "doi_url": "https://doi.org/10.1056/NEJMoa2034577",
  "pmc_url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7745181/",
  "cited_by_count": 9193,
  "cited_by": [
    "43086234",
    "43083828",
    "43083802",
    "43083782",
    "43058094"
  ],
  "references_count": 13,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PubMed Article Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pubmed/articles/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"article_url": "https://pubmed.ncbi.nlm.nih.gov/31452104/"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
