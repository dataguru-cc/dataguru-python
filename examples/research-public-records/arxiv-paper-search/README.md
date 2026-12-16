# arXiv Paper Search API: Python example

Search arXiv by keyword and get matching preprints with titles, authors, abstracts, categories, submission and update dates, journal references, DOIs and PDF links.

A working Python example for the DataGuru **arXiv Paper Search API**, a arXiv scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/arxiv-paper-search/
- Documentation: https://dataguru.cc/documentation/arxiv-paper-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/arxiv/papers/search`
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
| `category` | string | no | Only return papers in this arXiv category, e.g. cs.CL, math.CO, hep-th or astro-ph.GA. |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "attention transformer", or an arXiv query such as "ti:transformer AND au:vaswani". |
| `sort` | string | no | Result order - relevance (best match first), date (newest submissions first) or updated (most recently revised first). Default: `relevance`. |

## Response

Top-level fields: `query`, `search_query`, `category`, `sort`, `page`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "graph neural networks",
  "search_query": "(all:graph AND all:neural AND all:networks) AND cat:cs.LG",
  "category": "cs.LG",
  "sort": "relevance",
  "page": 1,
  "total_results": 12348,
  "returned_results": 20,
  "results": [
    {
      "arxiv_id": "2206.13211",
      "version": "v2",
      "title": "Modern graph neural networks do worse than classical greedy algorithms in solving combinatorial optimization problems like maximum independent set",
      "abstract": "The recent work ``Combinatorial Optimization with Physics-Inspired Graph Neural Networks'' [Nat Mach Intell 4 (2022) 367] introduces a physics-inspired unsupervised Graph Neural Network (GNN) to solve combinatorial optimization problems on sparse graphs. To test the performances of these GNNs, the authors of the work show numerical results for two fundamental problems: maximum cut and maximum…",
      "authors": [
        "Maria Chiara Angelini",
        "Federico Ricci-Tersenghi"
      ],
      "published": "2022-06-27T11:54:01Z",
      "updated": "2023-01-02T21:41:14Z",
      "primary_category": "cs.LG",
      "categories": [
        "cs.LG",
        "cond-mat.dis-nn",
        "cs.AI",
        "math.OC"
      ],
      "comment": "Comment to \"Combinatorial Optimization with Physics-Inspired Graph Neural Networks'' [Nat Mach Intell 4 (2022) 367] https://www.nature.com/articles/s42256-022-00468-6",
      "journal_ref": "Nature Machine Intelligence (2022)",
      "doi": "10.1038/s42256-022-00589-y",
      "doi_url": "https://doi.org/10.1038/s42256-022-00589-y",
      "url": "https://arxiv.org/abs/2206.13211",
      "pdf_url": "https://arxiv.org/pdf/2206.13211v2"
    },
    {
      "arxiv_id": "2008.12578",
      "version": "v2",
      "title": "Graph Convolutional Neural Networks with Node Transition Probability-based Message Passing and DropNode Regularization",
      "abstract": "Graph convolutional neural networks (GCNNs) have received much attention recently, owing to their capability in handling graph-structured data. Among the existing GCNNs, many methods can be viewed as instances of a neural message passing motif; features of nodes are passed around their neighbors, aggregated and transformed to produce better nodes' representations. Nevertheless, these methods…",
      "authors": [
        "Tien Huu Do",
        "Duc Minh Nguyen",
        "Giannis Bekoulis",
        "Adrian Munteanu",
        "Nikos Deligiannis"
      ],
      "published": "2020-08-28T10:51:03Z",
      "updated": "2021-03-18T13:48:49Z",
      "primary_category": "cs.LG",
      "categories": [
        "cs.LG",
        "stat.ML"
      ],
      "comment": "Expert Systems with Applications, graph-based deep learning, graph neural networks, document classification",
      "journal_ref": "Expert Systems with Applications, 174 (2021), Elsevier",
      "doi": "10.1016/j.eswa.2021.114711",
      "doi_url": "https://doi.org/10.1016/j.eswa.2021.114711",
      "url": "https://arxiv.org/abs/2008.12578",
      "pdf_url": "https://arxiv.org/pdf/2008.12578v2"
    },
    {
      "arxiv_id": "2012.01380",
      "version": "v3",
      "title": "Deep Graph Neural Networks with Shallow Subgraph Samplers",
      "abstract": "While Graph Neural Networks (GNNs) are powerful models for learning representations on graphs, most state-of-the-art models do not have significant accuracy gain beyond two to three layers. Deep GNNs fundamentally need to address: 1). expressivity challenge due to oversmoothing, and 2). computation challenge due to neighborhood explosion. We propose a simple \"deep GNN, shallow sampler\" design…",
      "authors": [
        "Hanqing Zeng",
        "Muhan Zhang",
        "Yinglong Xia",
        "Ajitesh Srivastava",
        "Andrey Malevich"
      ],
      "published": "2020-12-02T18:23:48Z",
      "updated": "2022-03-23T05:52:16Z",
      "primary_category": "cs.LG",
      "categories": [
        "cs.LG"
      ],
      "comment": "The complete version of this paper is accepted to NeurIPS 2021, available on arXiv under the new title \"Decoupling the depth and scope of graph neural networks\" (arXiv:2201.07858). This version, \"Deep graph neural networks with shallow subgraph samplers\", is a short version and we withdraw it to avoid confusion. Please always refer to arXiv:2201.07858",
      "journal_ref": "",
      "doi": "",
      "doi_url": "",
      "url": "https://arxiv.org/abs/2012.01380",
      "pdf_url": "https://arxiv.org/pdf/2012.01380v3"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "arXiv Paper Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/arxiv/papers/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "attention transformer"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
- [Google Patents Patent Search](../../research-public-records/googlepatents-patent-search/) (https://dataguru.cc/apis/googlepatents-patent-search/)
