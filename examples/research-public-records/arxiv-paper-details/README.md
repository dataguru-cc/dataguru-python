# arXiv Paper Details API: Python example

Get an arXiv paper's full record, including abstract, authors, subjects, submission and revision dates, version history, comments, journal reference, DOI, license and PDF, HTML and source links.

A working Python example for the DataGuru **arXiv Paper Details API**, a arXiv scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/arxiv-paper-details/
- Documentation: https://dataguru.cc/documentation/arxiv-paper-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/arxiv/papers/details`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `paper_url` | string | yes | arXiv paper URL (e.g. https://arxiv.org/abs/1706.03762 or a /pdf/ link) or an arXiv id such as 1706.03762 or hep-th/9901001. |

## Response

Top-level fields: `arxiv_id`, `version`, `latest_version`, `title`, `abstract`, `authors`, `submitter`, `published`, `updated`, `primary_category`, `categories`, `subjects`, `comment`, `journal_ref`, `report_number`, `msc_class`, `acm_class`, `doi`, `doi_url`, `arxiv_doi`, `license`, `versions`, `url`, `pdf_url`, `html_url`, `source_url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "arxiv_id": "hep-th/9711200",
  "version": "v3",
  "latest_version": "v3",
  "title": "The Large N Limit of Superconformal Field Theories and Supergravity",
  "abstract": "We show that the large $N$ limit of certain conformal field theories in various dimensions include in their Hilbert space a sector describing supergravity on the product of Anti-deSitter spacetimes, spheres and other compact manifolds. This is shown by taking some branes in the full M/string theory and then taking a low energy limit where the field theory on the brane decouples from the bulk. We…",
  "authors": [
    {
      "name": "Juan M. Maldacena",
      "affiliations": []
    }
  ],
  "submitter": "Juan Maldacena",
  "published": "1997-11-27T23:53:13Z",
  "updated": "1998-01-22T15:42:41Z",
  "primary_category": "hep-th",
  "categories": [
    "hep-th"
  ],
  "subjects": [
    {
      "name": "High Energy Physics - Theory",
      "code": "hep-th"
    }
  ],
  "comment": "20 pages, harvmac, v2: section on AdS_2 corrected, references added, v3: More references and a sign in eqns 2.8 and 2.9 corrected",
  "journal_ref": "Adv.Theor.Math.Phys.2:231-252,1998",
  "report_number": "HUTP-98/A097",
  "msc_class": "",
  "acm_class": "",
  "doi": "10.1023/A:1026654312961",
  "doi_url": "https://doi.org/10.1023/A:1026654312961",
  "arxiv_doi": "10.48550/arXiv.hep-th/9711200",
  "license": "http://arxiv.org/licenses/assumed-1991-2003/",
  "versions": [
    {
      "version": "v1",
      "date": "1997-11-27T23:53:13Z",
      "size": "22 KB"
    },
    {
      "version": "v2",
      "date": "1997-12-08T18:59:11Z",
      "size": "23 KB"
    },
    {
      "version": "v3",
      "date": "1998-01-22T15:42:41Z",
      "size": "23 KB"
    }
  ],
  "url": "https://arxiv.org/abs/hep-th/9711200",
  "pdf_url": "https://arxiv.org/pdf/hep-th/9711200",
  "html_url": "",
  "source_url": "https://arxiv.org/src/hep-th/9711200",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "arXiv Paper Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/arxiv/papers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"paper_url": "https://arxiv.org/abs/1706.03762"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
