# Google Scholar Author Details API: Python example

Get a researcher's Google Scholar profile, including affiliation, verified email domain, homepage, research interests, citation count, h-index and i10-index, citations per year, co-authors and publications with citation counts.

A working Python example for the DataGuru **Google Scholar Author Details API**, a Google Scholar scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/googlescholar-author-details/
- Documentation: https://dataguru.cc/documentation/googlescholar-author-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/googlescholar/authors/details`
- Price: $0.0053 per successful request ($5.30 per 1,000). New accounts get $1.00 of free credit.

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
| `author_url` | string | yes | Google Scholar profile URL (e.g. https://scholar.google.com/citations?user=JicYPdAAAAAJ) or the 12-character author id. |
| `limit` | integer | no | Maximum number of publications to return (1-100). Default: `20`. |
| `sort` | string | no | Publication order - cited (most cited first), year (newest first) or title. Default: `cited`. |

## Response

Top-level fields: `author_id`, `name`, `profile_url`, `affiliation`, `organization`, `email_domain`, `homepage`, `photo`, `interests`, `metrics`, `citations_per_year`, `co_authors`, `sort`, `publication_count`, `publications`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "author_id": "JicYPdAAAAAJ",
  "name": "Geoffrey Hinton",
  "profile_url": "https://scholar.google.com/citations?user=JicYPdAAAAAJ&hl=en",
  "affiliation": "Emeritus Prof. Computer Science, University of Toronto",
  "organization": {
    "name": "University of Toronto",
    "org_id": "8515235176732148308",
    "url": "https://scholar.google.com/citations?view_op=view_org&hl=en&org=8515235176732148308"
  },
  "email_domain": "cs.toronto.edu",
  "homepage": "http://www.cs.toronto.edu/~hinton",
  "photo": "https://scholar.googleusercontent.com/citations?view_op=medium_photo&user=JicYPdAAAAAJ&citpid=2",
  "interests": [
    {
      "name": "machine learning",
      "url": "https://scholar.google.com/citations?view_op=search_authors&hl=en&mauthors=label:machine_learning"
    },
    {
      "name": "psychology",
      "url": "https://scholar.google.com/citations?view_op=search_authors&hl=en&mauthors=label:psychology"
    },
    {
      "name": "artificial intelligence",
      "url": "https://scholar.google.com/citations?view_op=search_authors&hl=en&mauthors=label:artificial_intelligence"
    }
  ],
  "metrics": {
    "recent_since_year": 2021,
    "citations": {
      "all": 1125746,
      "recent": 657768
    },
    "h_index": {
      "all": 197,
      "recent": 134
    },
    "i10_index": {
      "all": 559,
      "recent": 410
    }
  },
  "citations_per_year": [
    {
      "year": 1990,
      "citations": 3494
    },
    {
      "year": 1991,
      "citations": 3780
    },
    {
      "year": 1992,
      "citations": 4161
    }
  ],
  "co_authors": [
    {
      "name": "Terrence Sejnowski",
      "author_id": "m1qAiOUAAAAJ",
      "affiliation": "Francis Crick Professor, Salk Institute, Distingished Professor, UC San Diego",
      "email_domain": "salk.edu",
      "profile_url": "https://scholar.google.com/citations?user=m1qAiOUAAAAJ&hl=en"
    },
    {
      "name": "George E. Dahl",
      "author_id": "ghbWy-0AAAAJ",
      "affiliation": "Google Inc.",
      "email_domain": "google.com",
      "profile_url": "https://scholar.google.com/citations?user=ghbWy-0AAAAJ&hl=en"
    },
    {
      "name": "Vinod Nair",
      "author_id": "RnoIxUwAAAAJ",
      "affiliation": "Research Scientist, DeepMind",
      "email_domain": "google.com",
      "profile_url": "https://scholar.google.com/citations?user=RnoIxUwAAAAJ&hl=en"
    }
  ],
  "publications": [
    {
      "position": 1,
      "title": "Imagenet classification with deep convolutional neural networks",
      "citation_id": "JicYPdAAAAAJ:VN7nJs4JPk0C",
      "url": "https://scholar.google.com/citations?view_op=view_citation&hl=en&user=JicYPdAAAAAJ&citation_for_view=JicYPdAAAAAJ%3AVN7nJs4JPk0C",
      "authors": "A Krizhevsky, I Sutskever, GE Hinton",
      "publication": "Advances in neural information processing systems 25",
      "year": 2012,
      "cited_by_count": 204442,
      "cited_by_url": "https://scholar.google.com/scholar?oi=bibs&hl=en&cites=2071317309766942398,1036029811429977192,13351982974043817797,1245391189097672202"
    },
    {
      "position": 2,
      "title": "Deep learning",
      "citation_id": "JicYPdAAAAAJ:C-SEpTPhZ1wC",
      "url": "https://scholar.google.com/citations?view_op=view_citation&hl=en&user=JicYPdAAAAAJ&citation_for_view=JicYPdAAAAAJ%3AC-SEpTPhZ1wC",
      "authors": "Y LeCun, Y Bengio, G Hinton",
      "publication": "Nature 521 (7553), 436-44",
      "year": 2015,
      "cited_by_count": 125850,
      "cited_by_url": "https://scholar.google.com/scholar?oi=bibs&hl=en&cites=5362332738201102290"
    },
    {
      "position": 3,
      "title": "Visualizing data using t-SNE",
      "citation_id": "JicYPdAAAAAJ:ZeXyd9-uunAC",
      "url": "https://scholar.google.com/citations?view_op=view_citation&hl=en&user=JicYPdAAAAAJ&citation_for_view=JicYPdAAAAAJ%3AZeXyd9-uunAC",
      "authors": "L van der Maaten, G Hinton",
      "publication": "Journal of Machine Learning Research 9 (Nov), 2579-2605",
      "year": 2008,
      "cited_by_count": 74349,
      "cited_by_url": "https://scholar.google.com/scholar?oi=bibs&hl=en&cites=487516874590466294,14270678001885118036,14096551975606545794,2979844096647099108,3174238712392571589,2839634327124015288"
    }
  ],
  "sort": "cited",
  "publication_count": 20,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Scholar Author Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/googlescholar/authors/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"author_url": "https://scholar.google.com/citations?user=JicYPdAAAAAJ"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
