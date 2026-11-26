# Google Images API: Python example

Search Google Images by keyword or image URL and extract image results, thumbnails, sources, and dimensions.

A working Python example for the DataGuru **Google Images API**, a Google Images scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-images/
- Documentation: https://dataguru.cc/documentation/google-images/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/images`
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
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `image_url` | string | no | Direct image URL for Google Lens visual search. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Maximum number of image results to return (1-100). Default: `20`. |
| `page` | integer | no | Page number of results. Default: `1`. |
| `query` | string | no | Search query for Google Images, e.g. "apple iphone 15". |
| `url` | string | no | Full Google Images search URL. |

## Response

Top-level fields: `total_time_taken`, `ads`, `images_results`, `pagination`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "total_time_taken": 0.0,
  "ads": [
    {
      "title": "string",
      "link": "https://example.com/..."
    }
  ],
  "images_results": [
    {
      "title": "string",
      "image": "string",
      "source": "string",
      "original": "string",
      "link": "https://example.com/...",
      "original_height": 0,
      "original_width": 0,
      "original_size": "string",
      "know_more_link": "https://example.com/...",
      "rank": 0
    }
  ],
  "pagination": {
    "current": "string",
    "next": "string",
    "page_no": {}
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Images",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/images" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.google.com/search?q=golden+retriever&udm=2"}'
```

## Related APIs

- [Google Search](../../search-engine/google-search/) (https://dataguru.cc/apis/google-search/)
- [Google News](../../search-engine/google-news/) (https://dataguru.cc/apis/google-news/)
- [Google Shopping](../../search-engine/google-shopping/) (https://dataguru.cc/apis/google-shopping/)
- [Brave Web Search](../../search-engine/brave-web-search/) (https://dataguru.cc/apis/brave-web-search/)
- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
