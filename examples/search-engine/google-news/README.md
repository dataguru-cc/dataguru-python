# Google News API: Python example

Search Google News articles with headlines, publishers, links, timestamps, and images.

A working Python example for the DataGuru **Google News API**, a Google News scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-news/
- Documentation: https://dataguru.cc/documentation/google-news/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/news`
- Price: $0.0021 per successful request ($2.10 per 1,000). New accounts get $1.00 of free credit.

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
    "query_displayed": "artificial intelligence",
    "url": "https://news.google.com/search?q=artificial+intelligence&hl=en-US&gl=US&ceid=US:en"
  },
  "menu_links": [
    {
      "title": "U.S.",
      "topic_token": "CAAqIggKIhxDQkFTRHdvSkwyMHZNRGxqTjNjd0VnSmxiaWdBUAE",
      "link": "https://news.google.com/topics/CAAqIggKIhxDQkFTRHdvSkwyMHZNRGxqTjNjd0VnSmxiaWdBUAE?hl=en-US&gl=US&ceid=US:en"
    },
    {
      "title": "World",
      "topic_token": "CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx1YlY4U0FtVnVHZ0pWVXlnQVAB",
      "link": "https://news.google.com/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRGx1YlY4U0FtVnVHZ0pWVXlnQVAB?hl=en-US&gl=US&ceid=US:en"
    },
    {
      "title": "Local",
      "topic_token": "CAAqHAgKIhZDQklTQ2pvSWJHOWpZV3hmZGpJb0FBUAE",
      "link": "https://news.google.com/topics/CAAqHAgKIhZDQklTQ2pvSWJHOWpZV3hmZGpJb0FBUAE?hl=en-US&gl=US&ceid=US:en"
    }
  ],
  "news_results": [
    {
      "title": "Stubb warned the G20 of a possible artificial intelligence disaster within six months",
      "snippet": "Stubb warned the G20 of a possible artificial intelligence disaster within six months Українські Національні Новини (УНН)",
      "author": "",
      "source": "Українські Національні Новини (УНН)",
      "lastUpdated": "Dec 14, 2026",
      "url": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
      "link": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
      "redirect_link": "https://news.google.com/rss/articles/CBMimAFBVV95cUxOY0hCcWhsb0N4OFA2a2JxRktnYVczek5wLVpSRFJ3NEkwaTd2dzlSRVVuMkdxdkg4SlZKVGNSbm1Wb2RGY3IzSkNmVUdkSVFOOWc2UW9pNG9ZUTJWMGpsQ2RfSEtfc1hhRDRDY1pVZjVmc1g5b3M4Mmk1QmQ2WXpBdXdyX0RyNkl2VWJHYWVRSHVfcDQ4c2hGX9IBlwFBVV95cUxOV1M1eXhGNzVvOF9nczV1OE1JejlacnF1ejBKbjM5WTVRZUNab0hqTGZGZGhXdlNRYnFJd3VENFZWWkREREpsRDZuN21Pb2tGYzNhREptdUoyQWlVY0liWXYxeVNIWld4XzJ2VkE5Y3NZUk9Vd0lod3NuVDlhQ3dsaF85T0FWX2lOaGliWFBHT2lFTzJwU1VZ?oc=5",
      "imgSrc": "",
      "thumbnail": "",
      "favicon": "https://www.google.com/s2/favicons?domain=unn.ua",
      "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://unn.ua&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "authors": [],
      "date": "2026-12-14T18:21:33.000Z",
      "rank": 1
    },
    {
      "title": "Even AI agents get distracted by video games, study finds",
      "snippet": "Even AI agents get distracted by video games, study finds The Guardian",
      "author": "",
      "source": "The Guardian",
      "lastUpdated": "Dec 15, 2026",
      "url": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
      "link": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
      "redirect_link": "https://news.google.com/rss/articles/CBMitwFBVV95cUxQWGN6MGJmTk5WS0gxUFVzbF9nX0NSbExYQzJKMGtYbERTUWwycGEzYWpYQzRjaHAwN1gtYXJ3SkgtZ2kzcGhVdWpkZV9wV1g4eTZJSGlDdGlfamJfNFFKR0VjVDNqY2U5Z0pNd0RiT21zaFhXajVlRmE2a1VXcnRfTC1NWXJGUmdBRXowb2EyR0o4OVJEZEEwQzc0RGtwY2U3Y0I1dmxvQ0p3dFpsM1dNNjR0cFlIM3M?oc=5",
      "imgSrc": "",
      "thumbnail": "",
      "favicon": "https://www.google.com/s2/favicons?domain=theguardian.com",
      "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://theguardian.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "authors": [],
      "date": "2026-12-15T10:00:00.000Z",
      "rank": 2
    },
    {
      "title": "Dangerous AI incident could be weeks away, warns PM",
      "snippet": "Dangerous AI incident could be weeks away, warns PM BBC",
      "author": "",
      "source": "BBC",
      "lastUpdated": "Dec 15, 2026",
      "url": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
      "link": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
      "redirect_link": "https://news.google.com/rss/articles/CBMiW0FVX3lxTE4zLTJyNWJvNldCNi0ydy1yQkV1S2VweXBSZVFuQ2thN3hMVndNNjh1SDdCekhIcEpGS3FZOUhVMEtfRllmWFhhcmpoYV9oSEVwd3E2d2pYVFpGX0U?oc=5",
      "imgSrc": "",
      "thumbnail": "",
      "favicon": "https://www.google.com/s2/favicons?domain=bbc.com",
      "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://bbc.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "authors": [],
      "date": "2026-12-15T10:49:58.000Z",
      "rank": 3
    }
  ],
  "articles": [
    {
      "article_data": {
        "headline": "Stubb warned the G20 of a possible artificial intelligence disaster within six months",
        "publisher_name": "Українські Національні Новини (УНН)",
        "publisher_favicon_logo": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://unn.ua&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "publication_datetime": "2026-12-14T18:21:33Z",
        "original_story_url": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
        "thumbnail_image": null,
        "snippet": "Stubb warned the G20 of a possible artificial intelligence disaster within six months Українські Національні Новини (УНН)",
        "author": "",
        "topic_tags": [
          "artificial intelligence"
        ],
        "related_coverage_clusters": [],
        "title": "Stubb warned the G20 of a possible artificial intelligence disaster within six months",
        "source": "Українські Національні Новини (УНН)",
        "lastUpdated": "Dec 14, 2026",
        "url": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
        "link": "https://unn.ua/en/news/stubb-warned-the-g20-about-a-possible-ai-catastrophe-within-six-months",
        "redirect_link": "https://news.google.com/rss/articles/CBMimAFBVV95cUxOY0hCcWhsb0N4OFA2a2JxRktnYVczek5wLVpSRFJ3NEkwaTd2dzlSRVVuMkdxdkg4SlZKVGNSbm1Wb2RGY3IzSkNmVUdkSVFOOWc2UW9pNG9ZUTJWMGpsQ2RfSEtfc1hhRDRDY1pVZjVmc1g5b3M4Mmk1QmQ2WXpBdXdyX0RyNkl2VWJHYWVRSHVfcDQ4c2hGX9IBlwFBVV95cUxOV1M1eXhGNzVvOF9nczV1OE1JejlacnF1ejBKbjM5WTVRZUNab0hqTGZGZGhXdlNRYnFJd3VENFZWWkREREpsRDZuN21Pb2tGYzNhREptdUoyQWlVY0liWXYxeVNIWld4XzJ2VkE5Y3NZUk9Vd0lod3NuVDlhQ3dsaF85T0FWX2lOaGliWFBHT2lFTzJwU1VZ?oc=5",
        "imgSrc": "",
        "thumbnail": "",
        "favicon": "https://www.google.com/s2/favicons?domain=unn.ua",
        "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://unn.ua&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "authors": [],
        "date": "2026-12-14T18:21:33.000Z",
        "rank": 1
      }
    },
    {
      "article_data": {
        "headline": "Even AI agents get distracted by video games, study finds",
        "publisher_name": "The Guardian",
        "publisher_favicon_logo": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://theguardian.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "publication_datetime": "2026-12-15T10:00:00Z",
        "original_story_url": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
        "thumbnail_image": null,
        "snippet": "Even AI agents get distracted by video games, study finds The Guardian",
        "author": "",
        "topic_tags": [
          "artificial intelligence"
        ],
        "related_coverage_clusters": [],
        "title": "Even AI agents get distracted by video games, study finds",
        "source": "The Guardian",
        "lastUpdated": "Dec 15, 2026",
        "url": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
        "link": "https://www.theguardian.com/technology/2026/dec/15/ai-cyber-attacks-distracted-video-games-study-tetris-frogger-pong",
        "redirect_link": "https://news.google.com/rss/articles/CBMitwFBVV95cUxQWGN6MGJmTk5WS0gxUFVzbF9nX0NSbExYQzJKMGtYbERTUWwycGEzYWpYQzRjaHAwN1gtYXJ3SkgtZ2kzcGhVdWpkZV9wV1g4eTZJSGlDdGlfamJfNFFKR0VjVDNqY2U5Z0pNd0RiT21zaFhXajVlRmE2a1VXcnRfTC1NWXJGUmdBRXowb2EyR0o4OVJEZEEwQzc0RGtwY2U3Y0I1dmxvQ0p3dFpsM1dNNjR0cFlIM3M?oc=5",
        "imgSrc": "",
        "thumbnail": "",
        "favicon": "https://www.google.com/s2/favicons?domain=theguardian.com",
        "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://theguardian.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "authors": [],
        "date": "2026-12-15T10:00:00.000Z",
        "rank": 2
      }
    },
    {
      "article_data": {
        "headline": "Dangerous AI incident could be weeks away, warns PM",
        "publisher_name": "BBC",
        "publisher_favicon_logo": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://bbc.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "publication_datetime": "2026-12-15T10:49:58Z",
        "original_story_url": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
        "thumbnail_image": null,
        "snippet": "Dangerous AI incident could be weeks away, warns PM BBC",
        "author": "",
        "topic_tags": [
          "artificial intelligence"
        ],
        "related_coverage_clusters": [],
        "title": "Dangerous AI incident could be weeks away, warns PM",
        "source": "BBC",
        "lastUpdated": "Dec 15, 2026",
        "url": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
        "link": "https://www.bbc.com/news/articles/cm0ev0nq0e40o",
        "redirect_link": "https://news.google.com/rss/articles/CBMiW0FVX3lxTE4zLTJyNWJvNldCNi0ydy1yQkV1S2VweXBSZVFuQ2thN3hMVndNNjh1SDdCekhIcEpGS3FZOUhVMEtfRllmWFhhcmpoYV9oSEVwd3E2d2pYVFpGX0U?oc=5",
        "imgSrc": "",
        "thumbnail": "",
        "favicon": "https://www.google.com/s2/favicons?domain=bbc.com",
        "icon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://bbc.com&client=NEWS_360&size=96&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
        "authors": [],
        "date": "2026-12-15T10:49:58.000Z",
        "rank": 3
      }
    }
  ],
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
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
