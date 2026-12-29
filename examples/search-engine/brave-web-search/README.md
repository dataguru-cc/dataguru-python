# Brave Web Search API: Python example

Run a Brave Search web query and get the organic results with titles, links, snippets and dates, plus related questions and searches.

A working Python example for the DataGuru **Brave Web Search API**, a Brave Search scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/brave-web-search/
- Documentation: https://dataguru.cc/documentation/brave-web-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/brave/search`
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
| `limit` | integer | no | Maximum number of organic results to return (1-50). Default: `20`. |
| `location` | string | no | Two-letter country code to localise results (default US). |
| `query` | string | yes | Search keywords, e.g. "what is dns". |

## Response

Top-level fields: `search_parameters`, `returned_results`, `organic_results`, `people_also_ask`, `related_searches`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_parameters": {
    "query": "string",
    "location": "string",
    "limit": 0,
    "url": "https://example.com/..."
  },
  "returned_results": 0,
  "organic_results": [
    {
      "position": 0,
      "title": "string",
      "link": "https://example.com/...",
      "displayed_link": "https://example.com/...",
      "source": "string",
      "domain": "string",
      "snippet": "string",
      "date": "2026-01-01T12:00:00Z",
      "highlighted_keywords": [
        "string"
      ],
      "favicon": "string",
      "thumbnail": "string"
    }
  ],
  "people_also_ask": [
    {
      "question": "string",
      "answer": "string",
      "link": "https://example.com/...",
      "title": "string"
    }
  ],
  "related_searches": [
    {
      "query": "string",
      "link": "https://example.com/..."
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Brave Web Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/brave/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "what is dns"}'
```

## Related APIs

- [Google Search](../../search-engine/google-search/) (https://dataguru.cc/apis/google-search/)
- [Google Images](../../search-engine/google-images/) (https://dataguru.cc/apis/google-images/)
- [Google News](../../search-engine/google-news/) (https://dataguru.cc/apis/google-news/)
- [Google Shopping](../../search-engine/google-shopping/) (https://dataguru.cc/apis/google-shopping/)
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
