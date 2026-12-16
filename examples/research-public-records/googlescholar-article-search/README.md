# Google Scholar Article Search API: Python example

Search Google Scholar by keyword and get matching articles, books and citations with authors and their profile ids, publication venue, year, snippet, citation count, related and version links, and full-text PDF/HTML links.

A working Python example for the DataGuru **Google Scholar Article Search API**, a Google Scholar scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/googlescholar-article-search/
- Documentation: https://dataguru.cc/documentation/googlescholar-article-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlescholar/articles/search`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of results to return (1-20). Default: `10`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords, a title or an author, e.g. "attention is all you need". |
| `year_from` | integer | no | Only return works published in or after this year, e.g. 2020. |
| `year_to` | integer | no | Only return works published in or before this year, e.g. 2024. |

## Response

Top-level fields: `query`, `page`, `year_from`, `year_to`, `search_url`, `total_results`, `has_next_page`, `result_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "attention is all you need",
  "page": 1,
  "year_from": 2017,
  "year_to": 2024,
  "search_url": "https://scholar.google.com/scholar?hl=en&q=attention+is+all+you+need&num=10&as_ylo=2017&as_yhi=2024",
  "total_results": 17000,
  "has_next_page": true,
  "result_count": 10,
  "results": [
    {
      "position": 1,
      "result_id": "5Gohgn6QFikJ",
      "title": "Attention is all you need",
      "url": "https://proceedings.neurips.cc/paper_files/paper/7181-attention-is",
      "type": null,
      "authors": [
        {
          "name": "A Vaswani",
          "author_id": "oR9sCGYAAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=oR9sCGYAAAAJ&hl=en"
        },
        {
          "name": "N Shazeer",
          "author_id": "wsGvgA8AAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=wsGvgA8AAAAJ&hl=en"
        }
      ],
      "byline": "A Vaswani, N Shazeer, N Parmar… - Advances in neural …, 2017 - proceedings.neurips.cc",
      "publication": "Advances in neural …",
      "year": 2017,
      "source": "proceedings.neurips.cc",
      "snippet": "… to attend to all positions in the decoder up to and including that position. We need to prevent … We implement this inside of scaled dot-product attention by masking out (setting to −∞)",
      "cited_by_count": 289497,
      "cited_by_url": "https://scholar.google.com/scholar?cites=2960712678066186980&as_sdt=2005&sciodt=0,5&hl=en",
      "cites_id": "2960712678066186980",
      "cluster_id": "2960712678066186980",
      "related_articles_url": "https://scholar.google.com/scholar?q=related:5Gohgn6QFikJ:scholar.google.com/&scioq=attention+is+all+you+need&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "versions_count": 26,
      "versions_url": "https://scholar.google.com/scholar?cluster=2960712678066186980&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "resources": [
        {
          "file_format": "PDF",
          "domain": "neurips.cc",
          "url": "https://proceedings.neurips.cc/paper_files/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Paper.pdf?src_trk=em66c5166b7bad47.12959706424423622"
        }
      ]
    },
    {
      "position": 3,
      "result_id": "D1xX6ZDIyDIJ",
      "title": "Hopfield networks is all you need",
      "url": "https://arxiv.org/abs/2008.02217",
      "type": null,
      "authors": [
        {
          "name": "H Ramsauer",
          "author_id": "N9fjFCUAAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=N9fjFCUAAAAJ&hl=en"
        },
        {
          "name": "B Schäfl",
          "author_id": "v-p4TbEAAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=v-p4TbEAAAAJ&hl=en"
        }
      ],
      "byline": "H Ramsauer, B Schäfl, J Lehner, P Seidl… - arXiv preprint arXiv …, 2020 - arxiv.org",
      "publication": "arXiv preprint arXiv …",
      "year": 2020,
      "source": "arxiv.org",
      "snippet": "… We first define what we mean by storing and retrieving patterns using a modern Hopfield … In contrast to the these binary modern Hopfield networks, we focus on modern Hopfield",
      "cited_by_count": 1379,
      "cited_by_url": "https://scholar.google.com/scholar?cites=3659395221954190351&as_sdt=2005&sciodt=0,5&hl=en",
      "cites_id": "3659395221954190351",
      "cluster_id": "3659395221954190351",
      "related_articles_url": "https://scholar.google.com/scholar?q=related:D1xX6ZDIyDIJ:scholar.google.com/&scioq=attention+is+all+you+need&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "versions_count": 7,
      "versions_url": "https://scholar.google.com/scholar?cluster=3659395221954190351&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "resources": [
        {
          "file_format": "PDF",
          "domain": "arxiv.org",
          "url": "https://arxiv.org/pdf/2008.02217"
        }
      ]
    },
    {
      "position": 9,
      "result_id": "XgA0_X3oveMJ",
      "title": "Attention is all you need study notes",
      "url": null,
      "type": "CITATION][C",
      "authors": [
        {
          "name": "A Vaswani",
          "author_id": "oR9sCGYAAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=oR9sCGYAAAAJ&hl=en"
        },
        {
          "name": "N Shazeer",
          "author_id": "wsGvgA8AAAAJ",
          "profile_url": "https://scholar.google.com/citations?user=wsGvgA8AAAAJ&hl=en"
        }
      ],
      "byline": "A Vaswani, N Shazeer, N Parmar, J Uszkoreit, L Jones… - Attention Is All You Need …, 2023",
      "publication": "Attention Is All You Need …",
      "year": 2023,
      "source": null,
      "snippet": null,
      "cited_by_count": 10,
      "cited_by_url": "https://scholar.google.com/scholar?cites=16410528245024555102&as_sdt=2005&sciodt=0,5&hl=en",
      "cites_id": "16410528245024555102",
      "cluster_id": "16410528245024555102",
      "related_articles_url": "https://scholar.google.com/scholar?q=related:XgA0_X3oveMJ:scholar.google.com/&scioq=attention+is+all+you+need&hl=en&as_sdt=0,5&as_ylo=2017&as_yhi=2024",
      "versions_count": null,
      "versions_url": null,
      "resources": []
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Scholar Article Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlescholar/articles/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "attention is all you need"}'
```

## Related APIs

- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
