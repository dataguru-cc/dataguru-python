# Google Search API: Python example

Run a Google web search and get the organic results with titles, links and snippets.

A working Python example for the DataGuru **Google Search API**, a Google Search scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-search/
- Documentation: https://dataguru.cc/documentation/google-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/search`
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
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Number of organic results to return (1-50). Default: `10`. |
| `query` | string | yes | Search query, e.g. "what is dns". |
| `resolve_links` | boolean | no | Google links each result through a google.com/goto redirect. Set true to get each result's real URL instead; each link resolved is billed as one extra request at this API's price. Default: `False`. |

## Response

Top-level fields: `search_information`, `total_time_taken`, `ai_overview`, `inline_images`, `inline_videos`, `organic_results`, `related_searches`, `dmca_message`, `pagination`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_information": {
    "time_taken": 0.0,
    "total_results": 0,
    "query_displayed": "string",
    "organic_results_state": "string",
    "original_query_yields_zero_results": false,
    "url": "https://example.com/..."
  },
  "total_time_taken": 0.0,
  "ai_overview": {
    "text_blocks": [
      {
        "type": "heading",
        "snippet": "string",
        "snippet_highlighted_words": [
          "string"
        ],
        "list": [
          {
            "snippet": "string"
          }
        ]
      }
    ],
    "references": [
      {
        "title": "string",
        "link": "https://example.com/...",
        "source": "string"
      }
    ]
  },
  "inline_images": [
    {
      "source": "string",
      "thumbnail": "string",
      "title": "string",
      "link": "https://example.com/..."
    }
  ],
  "inline_videos": [
    {
      "title": "string",
      "source": "string",
      "date": "2026-01-01T12:00:00Z",
      "thumbnail": "string",
      "platform": "string",
      "duration": "string",
      "position": 0
    }
  ],
  "organic_results": [
    {
      "title": "string",
      "link": "https://example.com/...",
      "domain": "string",
      "displayed_link": "https://example.com/...",
      "favicon": "string",
      "source": "string",
      "snippet": "string",
      "highlighted_keywords": [
        "string"
      ],
      "inline_snippet": "string",
      "rank": 0,
      "page_rank": 0,
      "redirect_link": "https://example.com/..."
    }
  ],
  "related_searches": [
    {
      "query": "string",
      "link": "https://example.com/..."
    }
  ],
  "dmca_message": {
    "text": "string",
    "links": [
      "string"
    ]
  },
  "pagination": {
    "current": "string",
    "next": "string",
    "page_no": {}
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "what is dns"}'
```

## Related APIs

- [Google Images](../../search-engine/google-images/) (https://dataguru.cc/apis/google-images/)
- [Google News](../../search-engine/google-news/) (https://dataguru.cc/apis/google-news/)
- [Google Shopping](../../search-engine/google-shopping/) (https://dataguru.cc/apis/google-shopping/)
- [Brave Web Search](../../search-engine/brave-web-search/) (https://dataguru.cc/apis/brave-web-search/)
- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
