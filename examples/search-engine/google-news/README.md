# Google News API: Python example

Search Google News articles with headlines, publishers, links, timestamps, and images.

A working Python example for the DataGuru **Google News API**, a Google News scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-news/
- Documentation: https://dataguru.cc/documentation/google-news/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/news`
- Price: $0.005 per successful request ($5.00 per 1,000). New accounts get $1.00 of free credit.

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
| `ceid` | string | no | Google News edition identifier (e.g. US:en, GB:en). Default: `US:en`. |
| `country` | string | no | Country code to localise results, e.g. US, GB, DE. Default: `US`. |
| `language` | string | no | Interface language code, e.g. en-US, en, fr. Default: `en-US`. |
| `num_results` | integer | no | Number of news results to return (1-100). Default: `10`. |
| `query` | string | yes | Search query for news articles, e.g. "artificial intelligence". |
| `topic` | string | no | Google News topic ID (e.g. "TECHNOLOGY", "BUSINESS"). |
| `url` | string | no | Full Google News URL to scrape directly. |

## Response

Top-level fields: `search_information`, `menu_links`, `news_results`, `articles`, `pagination`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_information": {
    "query_displayed": "string",
    "url": "https://example.com/..."
  },
  "menu_links": [
    {
      "title": "string",
      "topic_token": "string",
      "link": "https://example.com/..."
    }
  ],
  "news_results": [
    {
      "title": "string",
      "snippet": "string",
      "author": "string",
      "source": "string",
      "lastUpdated": "string",
      "url": "https://example.com/...",
      "link": "https://example.com/...",
      "redirect_link": "https://example.com/...",
      "imgSrc": "string",
      "thumbnail": "string",
      "favicon": "string",
      "icon": "string",
      "authors": [
        "string"
      ],
      "date": "2026-01-01T12:00:00Z",
      "rank": 0
    }
  ],
  "articles": [
    {
      "article_data": {
        "headline": "string",
        "publisher_name": "string",
        "publisher_favicon_logo": "string",
        "publication_datetime": "string",
        "original_story_url": "https://example.com/...",
        "thumbnail_image": "string",
        "author": "string",
        "topic_tags": [
          "string"
        ],
        "related_coverage_clusters": [
          "string"
        ],
        "title": "string",
        "snippet": "string",
        "source": "string",
        "lastUpdated": "string",
        "url": "https://example.com/...",
        "link": "https://example.com/...",
        "redirect_link": "https://example.com/...",
        "imgSrc": "string",
        "thumbnail": "string",
        "favicon": "string",
        "icon": "string",
        "authors": [
          "string"
        ],
        "date": "2026-01-01T12:00:00Z",
        "rank": 0
      }
    }
  ],
  "pagination": {
    "current": "string",
    "next": "string"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google News",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/news" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "artificial intelligence"}'
```

## Related APIs

- [Google Search](../../search-engine/google-search/) (https://dataguru.cc/apis/google-search/)
- [Google Images](../../search-engine/google-images/) (https://dataguru.cc/apis/google-images/)
- [Google Shopping](../../search-engine/google-shopping/) (https://dataguru.cc/apis/google-shopping/)
- [Brave Web Search](../../search-engine/brave-web-search/) (https://dataguru.cc/apis/brave-web-search/)
- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
