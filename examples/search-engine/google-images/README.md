# Google Images API: Python example

Search Google Images by keyword or image URL and extract image results, thumbnails, sources, and dimensions.

A working Python example for the DataGuru **Google Images API**, a Google Images scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-images/
- Documentation: https://dataguru.cc/documentation/google-images/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/images`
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
  "total_time_taken": 4.18,
  "ads": [],
  "images_results": [
    {
      "title": "Golden Retriever: Pros, Cons & Diet Guide | Ollie",
      "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSe1mLcW_M8xRI0J5UcnG6soPw9kd8XQOgz7Y4sOLFZoA&s=10",
      "source": "blog.ollie.com",
      "original": "https://blog.ollie.com/wp-content/uploads/250506_Livingroom_SHOT-10_0173_FR-scaled.jpg",
      "link": "https://blog.ollie.com/breed-deets-golden-retriever/",
      "original_height": 1707,
      "original_width": 2560,
      "original_size": "522KB",
      "know_more_link": "https://www.google.com/search/about-this-image?img=H4sIAAAAAAAA_wEYAOf_ChYIoPekj-aVpYupARD5lKqYhdv1_OQBi7fKShgAAAA%3D&q=https://blog.ollie.com/breed-deets-golden-retriever/&ctx=iv&hl=en-US",
      "rank": 1
    },
    {
      "title": "Golden Retriever - Wikipedia",
      "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSf_h7fhJjUw5NqBTiW32gyszhvIIOiJhqudMMLEgn6eQ&s=10",
      "source": "en.wikipedia.org",
      "original": "https://upload.wikimedia.org/wikipedia/commons/b/bd/Golden_Retriever_Dukedestiny01_drvd.jpg?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=original",
      "link": "https://en.wikipedia.org/wiki/Golden_Retriever",
      "original_height": 515,
      "original_width": 652,
      "original_size": "162KB",
      "know_more_link": "https://www.google.com/search/about-this-image?img=H4sIAAAAAAAA_-MS4Zi4fe601ataPnkLzO9omP1216FnJQBzqlhUFgAAAA%3D%3D&q=https://en.wikipedia.org/wiki/Golden_Retriever&ctx=iv&hl=en-US",
      "rank": 2
    },
    {
      "title": "Golden Retriever Dog Breed & Adoption Info | Petfinder",
      "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTGLD7IBfZXcCciGqsdsHOzf_k4lkcbS9dAjUmtcOPgYg&s=10",
      "source": "www.petfinder.com",
      "original": "https://consumer-cms.petfinder.com/sites/default/files/images/content/Golden%20Retriever%201.jpg",
      "link": "https://www.petfinder.com/dogs-and-puppies/breeds/golden-retriever/",
      "original_height": 5394,
      "original_width": 6447,
      "original_size": "2.2MB",
      "know_more_link": "https://www.google.com/search/about-this-image?img=H4sIAAAAAAAA_-MS5ehsWfez987ODW8YBc7POLzi__vGmSEAZB0RTBcAAAA%3D&q=https://www.petfinder.com/dogs-and-puppies/breeds/golden-retriever/&ctx=iv&hl=en-US",
      "rank": 3
    }
  ],
  "pagination": {
    "current": "1",
    "next": "https://www.google.com/search?q=golden+retriever&sca_esv=735863b49be0b17d&udm=2&hl=en&gl=us&sxsrf=AKL5yDhV9C5i52MQ3SoGmQYZr57QLYcRUg:1797340009865&ei=aTsha-ulNKHVkdUP0O656Qs&start=10&sa=N",
    "page_no": {
      "2": "https://www.google.com/search?q=golden+retriever&sca_esv=735863b49be0b17d&udm=2&hl=en&gl=us&sxsrf=AKL5yDhV9C5i52MQ3SoGmQYZr57QLYcRUg:1797340009865&ei=aTsha-ulNKHVkdUP0O656Qs&start=10&sa=N"
    }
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
- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
