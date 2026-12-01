# Apps & Software APIs

Python examples for DataGuru's apps & software APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Apple App Store App Details API

Scrape Apple App Store app metadata, pricing, in-app purchases, ratings, version history, screenshots, video previews, privacy nutrition labels, reviews, and related apps.

- API page: [https://dataguru.cc/apis/applestore-app/](https://dataguru.cc/apis/applestore-app/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/applestore/app`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/applestore-app](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/applestore-app)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "applestore-app",
            target="1232780281",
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
| `country` | string | no | Two-letter App Store country code (e.g. us, gb, de) Default: `us`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Apple App Store app ID (e.g. 1232780281 or id1232780281) or full app URL |

## Apple App Store Search API

Search the Apple App Store by keyword and scrape app results including bundle ID, title, developer, ratings, pricing, screenshots, and promo videos.

- API page: [https://dataguru.cc/apis/applestore-search/](https://dataguru.cc/apis/applestore-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/applestore/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/apps-software/applestore-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/applestore-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "applestore-search",
            query="notion",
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
| `country` | string | no | Two-letter App Store country code (e.g. us, gb) Default: `us`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `platform` | string | no | Target Apple platform (iphone, ipad, mac) Default: `iphone`. |
| `query` | string | yes | Search query term (e.g. notion, minecraft) or full Apple App Store search URL |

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

## GitHub AI Dataset & Documentation Collection API

Extract structured documentation sections, code snippets, file trees, and issue QA instruction-tuning pairs from GitHub repositories and issues for training AI models.

- API page: [https://dataguru.cc/apis/github-dataset-collection/](https://dataguru.cc/apis/github-dataset-collection/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/github/dataset-collection`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/github-dataset-collection](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/github-dataset-collection)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "github-dataset-collection",
            target="psf/requests",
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
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | GitHub repository URL (e.g. psf/requests) or issue URL (e.g. psf/requests/issues/7650) |

## GitHub Developer Talent Sourcing & Profiles API

Scrape GitHub developer profile information for technical recruiting and talent sourcing, including contact links, company, location, followers, and pinned repositories with stars.

- API page: [https://dataguru.cc/apis/github-talent-sourcing/](https://dataguru.cc/apis/github-talent-sourcing/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/github/talent-sourcing`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/github-talent-sourcing](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/github-talent-sourcing)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        # Replace the example value with a real one before running.
        data = dg.call(
            "github-talent-sourcing",
            target="<github-username>",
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
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | GitHub username (e.g. torvalds, tiangolo) or full GitHub profile URL |

## GitHub Repository Details & Metrics API

Scrape comprehensive GitHub repository details including stars, forks, watchers, open issues, PR counts, topics, license, default branch, creation date, and description.

- API page: [https://dataguru.cc/apis/github-repo-details/](https://dataguru.cc/apis/github-repo-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/github/repo-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/github-repo-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/github-repo-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "github-repo-details",
            target="tiangolo/fastapi",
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
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Repository in 'owner/repo' format (e.g. tiangolo/fastapi) or full GitHub repository URL |

## Google Play Store App Details API

Scrape Google Play Store app metadata, developer contact info, pricing, installs, ratings, release notes, screenshots, promo video, Data Safety privacy labels, permissions, reviews, and related apps.

- API page: [https://dataguru.cc/apis/playstore-app/](https://dataguru.cc/apis/playstore-app/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/playstore/app`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/playstore-app](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/playstore-app)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "playstore-app",
            target="notion.id",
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
| `country` | string | no | Two-letter Google Play country code (e.g. US, GB, DE) Default: `US`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `language` | string | no | Language code (e.g. en, es, fr) Default: `en`. |
| `target` | string | yes | Google Play package ID (e.g. notion.id, com.mojang.minecraftpe) or full Google Play app details URL |

## Google Play Store Search API

Search the Google Play Store by keyword and scrape app results including package ID, title, developer, category, ratings, downloads, pricing, screenshots, and promo video.

- API page: [https://dataguru.cc/apis/playstore-search/](https://dataguru.cc/apis/playstore-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/playstore/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/apps-software/playstore-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/playstore-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "playstore-search",
            query="notion",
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
| `country` | string | no | Two-letter Google Play country code (e.g. US, GB) Default: `US`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `language` | string | no | Language code (e.g. en, es) Default: `en`. |
| `query` | string | yes | Search query term (e.g. notion, minecraft) or full Google Play search URL |

## Product Hunt Leaderboard API

Scrape Product Hunt daily, yesterday, weekly, or monthly top product launches and leaderboards including rank, upvotes, comments, and topics.

- API page: [https://dataguru.cc/apis/producthunt-leaderboard/](https://dataguru.cc/apis/producthunt-leaderboard/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/producthunt/leaderboard`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/apps-software/producthunt-leaderboard](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/producthunt-leaderboard)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("producthunt-leaderboard")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | string | no | Maximum products to return per section Default: `5`. |
| `period` | string | no | Leaderboard time frame (day, yesterday, week, month, or all) Default: `all`. |

## Product Hunt Product Launch & Details API

Scrape Product Hunt product launch details, tagline, makers, upvotes, daily rank, pricing, reviews, awards, categories, and similar products.

- API page: [https://dataguru.cc/apis/producthunt-product/](https://dataguru.cc/apis/producthunt-product/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/producthunt/product`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/apps-software/producthunt-product](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/producthunt-product)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "producthunt-product",
            target="notion",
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
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Product Hunt product slug (e.g. s-space, notion) or full product URL |

## Stack Overflow & GitHub Developer Ecosystem API

Scrape developer ecosystem data combining GitHub repository metrics and Stack Overflow technical Q&A with accepted answers and code blocks.

- API page: [https://dataguru.cc/apis/stackoverflow-developer-ecosystem/](https://dataguru.cc/apis/stackoverflow-developer-ecosystem/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/stackoverflow/developer-ecosystem`
- Price: $0.0055 per successful request ($5.50 per 1,000)
- Example: [examples/apps-software/stackoverflow-developer-ecosystem](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/apps-software/stackoverflow-developer-ecosystem)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "stackoverflow-developer-ecosystem",
            target="huggingface/transformers",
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
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `so_url` | string | no | Optional Stack Overflow question URL |
| `target` | string | yes | GitHub repository (e.g. huggingface/transformers) or Stack Overflow question URL |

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
