# Real Estate APIs

Python examples for DataGuru's real estate APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Redfin Apartments Search API

Search apartments and rental listings on Redfin with rent ranges, amenities, and floor plans.

- API page: [https://dataguru.cc/apis/redfin-apartments/](https://dataguru.cc/apis/redfin-apartments/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/apartments`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/redfin-apartments](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/redfin-apartments)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "redfin-apartments",
            target="Austin",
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
| `target` | string | yes | City, ZIP, or Redfin apartments URL, e.g. Austin, TX |

## Redfin Property Details API

Scrape complete Redfin property details, Redfin Estimate, HOA fees, schools, tax assessment, and price history.

- API page: [https://dataguru.cc/apis/redfin-property-details/](https://dataguru.cc/apis/redfin-property-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/real-estate/redfin-property-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/redfin-property-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `property_url` | string | yes | Redfin home URL or property ID |

## Redfin Property Search API

Search homes for sale or rent on Redfin with prices, beds, baths, and property photos.

- API page: [https://dataguru.cc/apis/redfin-search/](https://dataguru.cc/apis/redfin-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/redfin-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/redfin-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "redfin-search",
            query="Austin",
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
| `listing_type` | string | no | Listing type: sale, rent, sold Default: `sale`. |
| `query` | string | yes | City, state, or ZIP, e.g. Austin, TX or 78701 |

## Rightmove Estate Agents API

Directory of estate agents and letting branches in a UK location on Rightmove.

- API page: [https://dataguru.cc/apis/rightmove-agents/](https://dataguru.cc/apis/rightmove-agents/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/agents`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/rightmove-agents](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/rightmove-agents)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "rightmove-agents",
            location="Manchester",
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
| `location` | string | yes | UK town or postcode, e.g. Manchester |

## Rightmove Property Details API

Extract property details, price, tenure, council tax band, EPC rating, agent info, and floorplans on Rightmove.

- API page: [https://dataguru.cc/apis/rightmove-property-details/](https://dataguru.cc/apis/rightmove-property-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/real-estate/rightmove-property-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/rightmove-property-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Rightmove property URL or property ID |

## Rightmove UK Property Search API

Search UK properties for sale or to rent on Rightmove.

- API page: [https://dataguru.cc/apis/rightmove-search/](https://dataguru.cc/apis/rightmove-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/rightmove-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/rightmove-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "rightmove-search",
            location="Manchester",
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
| `channel` | string | no | Channel: buy or rent Default: `buy`. |
| `location` | string | yes | UK town, postcode, or region, e.g. Manchester, London |
| `page` | integer | no | Results page number Default: `1`. |

## Trulia Property Details API

Extract home details, price, beds, baths, local crime stats, schools, and neighborhood reviews from Trulia.

- API page: [https://dataguru.cc/apis/trulia-property-details/](https://dataguru.cc/apis/trulia-property-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/real-estate/trulia-property-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/trulia-property-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Trulia property URL or address slug |

## Trulia Real Estate Agents API

Directory of local real estate agents on Trulia with ratings and past sales.

- API page: [https://dataguru.cc/apis/trulia-agents/](https://dataguru.cc/apis/trulia-agents/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/agents`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/trulia-agents](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/trulia-agents)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "trulia-agents",
            target="Austin, TX",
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
| `target` | string | yes | City, State, or ZIP code, e.g. Austin, TX |

## Trulia Real Estate Search API

Search homes for sale or rent on Trulia.

- API page: [https://dataguru.cc/apis/trulia-search/](https://dataguru.cc/apis/trulia-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/trulia-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/trulia-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "trulia-search",
            query="Austin, TX",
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
| `listing_type` | string | no | Listing type: sale, rent Default: `sale`. |
| `query` | string | yes | City, State or ZIP, e.g. Austin, TX |

## Zillow Property Details API

Scrape comprehensive Zillow home details, Zestimate, price history, property taxes, and school data.

- API page: [https://dataguru.cc/apis/zillow-property-details/](https://dataguru.cc/apis/zillow-property-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/real-estate/zillow-property-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zillow-property-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target_input` | string | yes | Zillow property URL or ZPID |

## Zillow Property Search API

Search homes for sale, for rent or recently sold on Zillow by city, neighborhood, or ZIP code.

- API page: [https://dataguru.cc/apis/zillow-search/](https://dataguru.cc/apis/zillow-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/zillow-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zillow-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "zillow-search",
            query="Austin",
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
| `listing_type` | string | no | Listing type: sale, rent or sold Default: `sale`. |
| `query` | string | yes | City, State or ZIP, e.g. Austin, TX |

## Zillow Real Estate Agents API

Search top real estate agents and brokers on Zillow with ratings and recent sales.

- API page: [https://dataguru.cc/apis/zillow-agents/](https://dataguru.cc/apis/zillow-agents/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/agents`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/zillow-agents](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zillow-agents)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "zillow-agents",
            target="Austin, TX",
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
| `target` | string | yes | City, State, or ZIP code, e.g. Austin, TX |

## Zoopla Property Details API

Extract UK property details, price, estimates, features, floorplans, and EPC rating on Zoopla.

- API page: [https://dataguru.cc/apis/zoopla-property-details/](https://dataguru.cc/apis/zoopla-property-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/zoopla/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/real-estate/zoopla-property-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zoopla-property-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Zoopla listing URL or property ID |

## Zoopla UK Property Search API

Search residential properties for sale or to rent across the UK on Zoopla.

- API page: [https://dataguru.cc/apis/zoopla-search/](https://dataguru.cc/apis/zoopla-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/zoopla/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/real-estate/zoopla-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/real-estate/zoopla-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "zoopla-search",
            query="London",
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
| `listing_type` | string | no | Listing type: sale, rent Default: `sale`. |
| `page` | integer | no | Page number Default: `1`. |
| `query` | string | yes | UK town, city, or postcode, e.g. London, Manchester |
