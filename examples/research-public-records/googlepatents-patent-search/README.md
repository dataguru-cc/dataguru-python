# Google Patents Patent Search API: Python example

Search Google Patents by keyword and get matching patents and applications with publication numbers, titles, snippets, inventors, assignees, priority, filing, grant and publication dates, PDF and drawing links, family status by country and the top assignees, inventors and CPC classes.

A working Python example for the DataGuru **Google Patents Patent Search API**, a Google Patents scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/googlepatents-patent-search/
- Documentation: https://dataguru.cc/documentation/googlepatents-patent-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlepatents/patents/search`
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

## Response

Top-level fields: `query`, `page`, `total_results`, `total_pages`, `returned_results`, `search_url`, `results`, `top_assignees`, `top_inventors`, `top_cpc_classes`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "noise cancellation headphones",
  "page": 1,
  "total_results": 115105,
  "total_pages": 50,
  "returned_results": 20,
  "search_url": "https://patents.google.com/?q=%28noise+cancellation+headphones%29",
  "results": [
    {
      "rank": 4,
      "publication_number": "JP7605221B2",
      "title": "Sound System",
      "snippet": "M is an integer equal to or greater than 1; a control system that generates a control signal for canceling noise from a signal of noise at a position close to the head of a user using a seat (hereinafter referred to as a noise signal); a silent speaker system including M speaker units (hereinafter …",
      "url": "https://patents.google.com/patent/JP7605221B2/en",
      "priority_date": "2020-10-28",
      "filing_date": "2020-10-28",
      "grant_date": "2024-12-24",
      "publication_date": "2024-12-24",
      "inventor": "勝宏 福井",
      "assignee": "日本電信電話株式会社",
      "language": "en",
      "pdf_url": "https://patentimages.storage.googleapis.com/52/09/6e/1d2bb849d178e5/JP7605221B2.pdf",
      "thumbnail_url": "https://patentimages.storage.googleapis.com/f4/8b/51/534c749724b97e/0007605221000001.png",
      "figures": [
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/55/cb/d1/73689daba2ea7f/0007605221000001.png",
          "full_url": "https://patentimages.storage.googleapis.com/5e/76/84/8918a83fdfc28a/0007605221000001.png"
        },
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/4d/42/b2/3586e8b5f08344/0007605221000002.png",
          "full_url": "https://patentimages.storage.googleapis.com/10/b7/b6/e23bd593826d9c/0007605221000002.png"
        }
      ],
      "family_status": [
        {
          "country_code": "WO",
          "state": "NOT_ACTIVE"
        },
        {
          "country_code": "US",
          "state": "ACTIVE"
        }
      ],
      "is_similar_document": true
    },
    {
      "rank": 10,
      "publication_number": "KR20220155305A",
      "title": "Sound reproduction device, signal processing device, signal processing method",
      "snippet": "A sound reproducing apparatus comprising: a first microphone used for noise canceling processing by a feedback method; a second microphone having a sound collecting surface in a direction different from that of the first microphone and used for noise canceling processing by a feedback method; and …",
      "url": "https://patents.google.com/patent/KR20220155305A/en",
      "priority_date": "2020-03-31",
      "filing_date": "2021-02-16",
      "grant_date": null,
      "publication_date": "2022-11-22",
      "inventor": "쇼고 신카이",
      "assignee": "소니그룹주식회사",
      "language": "en",
      "pdf_url": "https://patentimages.storage.googleapis.com/cf/bd/2b/bcc6bc9f64ef50/KR20220155305A.pdf",
      "thumbnail_url": "https://patentimages.storage.googleapis.com/62/b7/a9/12dbb3bd388336/pct00001.png",
      "figures": [
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/a8/13/ae/bcdbb8cd78ea6f/pct00001.png",
          "full_url": "https://patentimages.storage.googleapis.com/cc/47/b8/ec587699bac76c/pct00001.png"
        },
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/56/6d/12/d147428ddd61a8/pct00002.png",
          "full_url": "https://patentimages.storage.googleapis.com/c4/0c/5d/d77cecf6b34bb1/pct00002.png"
        }
      ],
      "family_status": [
        {
          "country_code": "WO",
          "state": "NOT_ACTIVE"
        },
        {
          "country_code": "EP",
          "state": "ACTIVE"
        }
      ],
      "is_similar_document": true
    },
    {
      "rank": 17,
      "publication_number": "US8675884B2",
      "title": "Method and a system for processing signals",
      "snippet": "A system for processing sound, the system including: (a) a processor, configured to process a first input signal that is detected by a first microphone at a detection moment, a second input signal that is detected by a second microphone at the detection moment, and a third input signal that is …",
      "url": "https://patents.google.com/patent/US8675884B2/en",
      "priority_date": "2008-05-22",
      "filing_date": "2009-05-24",
      "grant_date": "2014-03-18",
      "publication_date": "2014-03-18",
      "inventor": "Uri Yehuday",
      "assignee": "DSP Group",
      "language": "en",
      "pdf_url": "https://patentimages.storage.googleapis.com/6a/67/d3/19883ac2c7ff63/US8675884.pdf",
      "thumbnail_url": "https://patentimages.storage.googleapis.com/45/30/a2/02f2ae41706882/US08675884-20140318-D00000.png",
      "figures": [
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/84/e7/8a/498d4273cc4b16/US08675884-20140318-D00000.png",
          "full_url": "https://patentimages.storage.googleapis.com/fb/cf/3b/4093be6ea06a77/US08675884-20140318-D00000.png"
        },
        {
          "thumbnail_url": "https://patentimages.storage.googleapis.com/a1/db/6f/5240f5b6302ea6/US08675884-20140318-D00001.png",
          "full_url": "https://patentimages.storage.googleapis.com/41/c8/75/ef2ea00ece0625/US08675884-20140318-D00001.png"
        }
      ],
      "family_status": [
        {
          "country_code": "WO",
          "state": "NOT_ACTIVE"
        },
        {
          "country_code": "EP",
          "state": "NOT_ACTIVE"
        }
      ],
      "is_similar_document": false
    }
  ],
  "top_assignees": [
    {
      "name": "Bose Corporation",
      "count": 44
    },
    {
      "name": "Apple Inc.",
      "count": 35
    },
    {
      "name": "伯斯有限公司",
      "count": 28
    }
  ],
  "top_inventors": [
    {
      "name": "宏平 浅田",
      "count": 16
    },
    {
      "name": "李倩",
      "count": 10
    },
    {
      "name": "浅田宏平",
      "count": 10
    }
  ],
  "top_cpc_classes": [
    {
      "name": "H04R",
      "count": 729
    },
    {
      "name": "G10K",
      "count": 464
    },
    {
      "name": "G10L",
      "count": 192
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Patents Patent Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlepatents/patents/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "noise cancellation headphones"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
