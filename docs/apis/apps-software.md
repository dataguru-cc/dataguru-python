# Apps & Software APIs

Python examples for DataGuru's apps & software APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Capterra Software Details API

Get a software product's Capterra profile from its URL, including ratings and rating breakdown, review sentiment, pricing plans, pros and cons, features, integrations, alternatives, support and deployment options, reviewer demographics, FAQs and recent reviews.

- API page: [https://dataguru.cc/apis/capterra-software-details/](https://dataguru.cc/apis/capterra-software-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/capterra/software/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/capterra-software-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/capterra-software-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "capterra-software-details",
            product_url="https://www.capterra.com/p/61368/Salesforce/",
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
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `product_url` | string | yes | Full Capterra product URL (e.g. https://www.capterra.com/p/61368/Salesforce/). |

## Capterra Software Search API

Search Capterra by keyword or category URL and get the ranked software in the best matching category with ratings, review counts, rating breakdowns, vendors, descriptions, pricing and free trial flags, and related categories.

- API page: [https://dataguru.cc/apis/capterra-software-search/](https://dataguru.cc/apis/capterra-software-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/capterra/software/search`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/capterra-software-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/capterra-software-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "capterra-software-search",
            query="https://www.capterra.com/project-management-software/",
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
| `limit` | integer | no | Maximum number of products to return (1-25). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `page` | integer | no | Category results page (25 products per page). Default: `1`. |
| `query` | string | yes | Software keywords, e.g. "crm" or "project management", or a Capterra category URL (e.g. https://www.capterra.com/project-management-software/). |

## TrustRadius Software Details API

Get a software product's TrustRadius profile and reviews from its URL, including score, rating and review counts, star distribution, vendor, categories, review insights with pros and cons, reviewer breakdowns, installations by industry and a page of reviews with reviewer details.

- API page: [https://dataguru.cc/apis/trustradius-software-details/](https://dataguru.cc/apis/trustradius-software-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/trustradius/software/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/trustradius-software-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/trustradius-software-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "trustradius-software-details",
            product_url="https://www.trustradius.com/products/hubspot-crm/reviews",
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
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `page` | integer | no | Reviews page (10 reviews per page). Default: `1`. |
| `product_url` | string | yes | Full TrustRadius product URL (e.g. https://www.trustradius.com/products/hubspot-crm/reviews). |

## TrustRadius Software Search API

Search TrustRadius by keyword and get matching business software with star scores, rating and review counts, Top Rated categories, primary category and a short description.

- API page: [https://dataguru.cc/apis/trustradius-software-search/](https://dataguru.cc/apis/trustradius-software-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/trustradius/software/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/apps-software/trustradius-software-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/trustradius-software-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "trustradius-software-search",
            query="crm",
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
| `limit` | integer | no | Maximum number of products to return (1-25). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `page` | integer | no | Results page (25 products per page). Default: `1`. |
| `query` | string | yes | Software keywords or a product name, e.g. "crm" or "project management". |
| `sort` | string | no | Sort order - relevant, reviews (most reviewed), positive (highest rated), critical (lowest rated) or alpha (name). Default: `relevant`. |
