# Search Engine APIs

Python examples for DataGuru's search engine APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Brave Web Search API

Run a Brave Search web query and get the organic results with titles, links, snippets and dates, plus related questions and searches.

- API page: [https://dataguru.cc/apis/brave-web-search/](https://dataguru.cc/apis/brave-web-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/brave/search`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/search-engine/brave-web-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/brave-web-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "brave-web-search",
            query="what is dns",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of organic results to return (1-50). Default: `20`. |
| `location` | string | no | Two-letter country code to localise results (default US). |
| `query` | string | yes | Search keywords, e.g. "what is dns". |

## Google Images API

Search Google Images by keyword or image URL and extract image results, thumbnails, sources, and dimensions.

- API page: [https://dataguru.cc/apis/google-images/](https://dataguru.cc/apis/google-images/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/images`
- Price: $0.005 per successful request ($5.00 per 1,000)
- Example: [examples/search-engine/google-images](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-images)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "google-images",
            url="https://www.google.com/search?q=golden+retriever&udm=2",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `image_url` | string | no | Direct image URL for Google Lens visual search. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Maximum number of image results to return (1-100). Default: `20`. |
| `page` | integer | no | Page number of results. Default: `1`. |
| `query` | string | no | Search query for Google Images, e.g. "apple iphone 15". |
| `url` | string | no | Full Google Images search URL. |

## Google News API

Search Google News articles with headlines, publishers, links, timestamps, and images.

- API page: [https://dataguru.cc/apis/google-news/](https://dataguru.cc/apis/google-news/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/news`
- Price: $0.005 per successful request ($5.00 per 1,000)
- Example: [examples/search-engine/google-news](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-news)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "google-news",
            query="artificial intelligence",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `ceid` | string | no | Google News edition identifier (e.g. US:en, GB:en). Default: `US:en`. |
| `country` | string | no | Country code to localise results, e.g. US, GB, DE. Default: `US`. |
| `language` | string | no | Interface language code, e.g. en-US, en, fr. Default: `en-US`. |
| `num_results` | integer | no | Number of news results to return (1-100). Default: `10`. |
| `query` | string | yes | Search query for news articles, e.g. "artificial intelligence". |
| `topic` | string | no | Google News topic ID (e.g. "TECHNOLOGY", "BUSINESS"). |
| `url` | string | no | Full Google News URL to scrape directly. |

## Google Search API

Run a Google web search and get the organic results with titles, links and snippets.

- API page: [https://dataguru.cc/apis/google-search/](https://dataguru.cc/apis/google-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/search`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/search-engine/google-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "google-search",
            query="what is dns",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Number of organic results to return (1-50). Default: `10`. |
| `query` | string | yes | Search query, e.g. "what is dns". |
| `resolve_links` | boolean | no | Google links each result through a google.com/goto redirect. Set true to get each result's real URL instead; each link resolved is billed as one extra request at this API's price. Default: `False`. |

## Google Shopping API

Search Google Shopping for products, prices, merchants, ratings, reviews, and stock availability.

- API page: [https://dataguru.cc/apis/google-shopping/](https://dataguru.cc/apis/google-shopping/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/shopping`
- Price: $0.005 per successful request ($5.00 per 1,000)
- Example: [examples/search-engine/google-shopping](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/search-engine/google-shopping)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "google-shopping",
            query="Sony WH-1000XM5",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Maximum number of products to return (1-100). Default: `20`. |
| `query` | string | yes | Search keyword for products or full Google Shopping search URL, e.g. "Sony WH-1000XM5". |
| `url` | string | no | Full Google Shopping search URL. |
