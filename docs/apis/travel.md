# Travel APIs

Python examples for DataGuru's travel APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Airbnb Hotels Search API

Search boutique and hotel listings on Airbnb with ratings, pricing, and availability.

- API page: [https://dataguru.cc/apis/airbnb-hotels/](https://dataguru.cc/apis/airbnb-hotels/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/hotels`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/airbnb-hotels](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/airbnb-hotels)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "airbnb-hotels",
            destination="Paris, France",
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
| `adults` | integer | no | Number of adult guests Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City or region, e.g. Paris, France |
| `page` | integer | no | Page number Default: `1`. |

## Airbnb Listing Reviews API

Extract guest reviews, ratings, comments, and reviewer profiles for an Airbnb listing.

- API page: [https://dataguru.cc/apis/airbnb-reviews/](https://dataguru.cc/apis/airbnb-reviews/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/reviews`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/airbnb-reviews](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/airbnb-reviews)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Airbnb listing URL or listing ID |

## Airbnb Property Details API

Get detailed listing info for an Airbnb home including title, price, bedrooms, rating, host, and amenities.

- API page: [https://dataguru.cc/apis/airbnb-details/](https://dataguru.cc/apis/airbnb-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/airbnb-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/airbnb-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Airbnb listing URL or listing ID |

## Airbnb Search API

Search homes and vacation rentals on Airbnb by location, dates, and guests.

- API page: [https://dataguru.cc/apis/airbnb-search/](https://dataguru.cc/apis/airbnb-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/airbnb-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/airbnb-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "airbnb-search",
            query="Orlando",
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
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | City, state, or address to search, e.g. Orlando, FL |

## Booking.com Hotel Details API

Get a Booking.com property from its URL, including description, address, star rating, review scores and featured reviews, facilities, house rules, photos, room types and, for given dates, the available offers with prices.

- API page: [https://dataguru.cc/apis/booking-hotel-details/](https://dataguru.cc/apis/booking-hotel-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/booking-hotel-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/booking-hotel-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "booking-hotel-details",
            hotel_url="https://www.booking.com/hotel/sg/marina-bay-sands.html",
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
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Optional check-in date (YYYY-MM-DD) to get room offers and prices. |
| `checkout` | string | no | Optional checkout date (YYYY-MM-DD). Defaults to one night after check-in. |
| `children` | integer | no | Number of children (0-10), e.g. 2. Give each child's age in children_ages. |
| `children_ages` | string | no | Age of each child from 0 to 17, comma-separated (e.g. 6,10). One age per child; prices are for this party. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `hotel_url` | string | yes | Full Booking.com hotel URL (e.g. https://www.booking.com/hotel/sg/marina-bay-sands.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `rooms` | integer | no | Number of rooms (default 1). |

## Booking.com Hotel Search API

Search Booking.com for a destination and stay dates and get matching properties with prices for the stay, review scores, star ratings, locations, photos, room types and cancellation terms.

- API page: [https://dataguru.cc/apis/booking-hotel-search/](https://dataguru.cc/apis/booking-hotel-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/booking-hotel-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/booking-hotel-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "booking-hotel-search",
            query="Singapore",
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
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Check-in date (YYYY-MM-DD). Defaults to 14 days from today. |
| `checkout` | string | no | Checkout date (YYYY-MM-DD). Defaults to one night after check-in; stays up to 30 nights. |
| `children` | integer | no | Number of children (0-10), e.g. 2. Give each child's age in children_ages. |
| `children_ages` | string | no | Age of each child from 0 to 17, comma-separated (e.g. 6,10). One age per child; prices are for this party. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `limit` | integer | no | Maximum number of properties to return (1-100). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore", "Paris" or "Times Square, New York". |
| `rooms` | integer | no | Number of rooms (default 1). |

## DoorDash Restaurant Details API

Get a DoorDash restaurant from its URL, including cuisine tags, rating and review count, price level, address and coordinates, phone, website, opening and delivery hours, ordering status, service options, photos, the full menu with prices and photos, and recent reviews.

- API page: [https://dataguru.cc/apis/doordash-restaurant-details/](https://dataguru.cc/apis/doordash-restaurant-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/doordash/restaurants/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/doordash-restaurant-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/doordash-restaurant-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "doordash-restaurant-details",
            restaurant_url="https://www.doordash.com/store/starbelly-san-francisco-2324/",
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
| `restaurant_url` | string | yes | Full DoorDash restaurant URL (e.g. https://www.doordash.com/store/starbelly-san-francisco-2324/). |

## DoorDash Restaurant Search API

Find top DoorDash restaurants delivering in a US city, optionally for a cuisine, dish or name, with ratings, review counts, price level, categories, address, coordinates, delivery time and fee, popular dishes with prices and recent reviews.

- API page: [https://dataguru.cc/apis/doordash-restaurant-search/](https://dataguru.cc/apis/doordash-restaurant-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/doordash/restaurants/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/doordash-restaurant-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/doordash-restaurant-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "doordash-restaurant-search",
            city="San Francisco, CA",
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
| `city` | string | yes | US city and two-letter state code, e.g. "San Francisco, CA" or "Austin, TX". |
| `limit` | integer | no | Maximum number of restaurants to return (1-50). Default: `50`. |
| `query` | string | no | Optional cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "tacos". Leave empty to list the city's top restaurants. |

## Expedia Hotel Details API

Get an Expedia property from its URL, including star rating, address and coordinates, guest rating and review count, description, amenities by category, policies and fees, nearby places, FAQs and photos.

- API page: [https://dataguru.cc/apis/expedia-hotel-details/](https://dataguru.cc/apis/expedia-hotel-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/expedia/hotels/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/expedia-hotel-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/expedia-hotel-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "expedia-hotel-details",
            hotel_url="https://www.expedia.com/Paris-Hotels-Novotel-Paris-Centre-Bercy.h9732.Hotel-Information",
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
| `hotel_url` | string | yes | Full Expedia hotel URL (e.g. https://www.expedia.com/Paris-Hotels-Novotel-Paris-Centre-Bercy.h9732.Hotel-Information). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |

## Expedia Hotel Search API

Search Expedia for a destination and stay dates and get matching properties with nightly and total prices, guest ratings, review counts, neighborhoods, amenity highlights, refund options and photos.

- API page: [https://dataguru.cc/apis/expedia-hotel-search/](https://dataguru.cc/apis/expedia-hotel-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/expedia/hotels/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/expedia-hotel-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/expedia-hotel-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "expedia-hotel-search",
            query="Singapore",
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
| `adults` | integer | no | Number of adult guests in one room (default 2). |
| `checkin` | string | no | Check-in date (YYYY-MM-DD). Defaults to 14 days from today. |
| `checkout` | string | no | Checkout date (YYYY-MM-DD). Defaults to one night after check-in; stays up to 28 nights. |
| `limit` | integer | no | Maximum number of properties to return (1-100). Default: `50`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore", "Paris, France" or "Times Square, New York". |

## Google Flights Details API

Get specific flight details, airline contacts, emissions, and layover schedules on Google Flights.

- API page: [https://dataguru.cc/apis/google-flights-details/](https://dataguru.cc/apis/google-flights-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/google-flights/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/google-flights-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/google-flights-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "google-flights-details",
            flight_or_airline="Emirates",
            origin="Islamabad",
            destination="Dubai",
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
| `date` | string | no | Departure date (YYYY-MM-DD or today) Default: `today`. |
| `destination` | string | yes | Arrival city or airport code |
| `flight_or_airline` | string | yes | Airline name or flight identifier, e.g. Emirates |
| `origin` | string | yes | Departure city or airport code |

## Google Flights Search API

Search flights between origin and destination on Google Flights with prices, airlines, schedules, and duration.

- API page: [https://dataguru.cc/apis/google-flights-search/](https://dataguru.cc/apis/google-flights-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/google-flights/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/google-flights-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/google-flights-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "google-flights-search",
            destination="Dubai",
            origin="Islamabad",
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
| `date` | string | no | Flight departure date (YYYY-MM-DD or today/tomorrow) Default: `today`. |
| `destination` | string | yes | Arrival city or IATA airport code, e.g. Dubai, DXB, LHR |
| `origin` | string | yes | Departure city or IATA airport code, e.g. Islamabad, ISB, JFK |

## Grubhub Restaurant Details API

Get a Grubhub restaurant from its URL, including cuisines, rating and rating breakdown, price level, address and coordinates, phone, delivery and pickup hours, fees and order minimum, the full menu with prices and photos, and recent customer reviews.

- API page: [https://dataguru.cc/apis/grubhub-restaurant-details/](https://dataguru.cc/apis/grubhub-restaurant-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/grubhub/restaurants/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/grubhub-restaurant-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/grubhub-restaurant-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "grubhub-restaurant-details",
            restaurant_url="https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397",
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
| `restaurant_url` | string | yes | Full Grubhub restaurant URL (e.g. https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397). |

## Grubhub Restaurant Search API

Find Grubhub restaurants delivering to (or offering pickup near) a US address or coordinates, optionally for a cuisine, dish or name, with ratings, price level, cuisines, address, coordinates, distance, delivery time, fees and order minimum.

- API page: [https://dataguru.cc/apis/grubhub-restaurant-search/](https://dataguru.cc/apis/grubhub-restaurant-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/grubhub/restaurants/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/grubhub-restaurant-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/grubhub-restaurant-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "grubhub-restaurant-search",
            query="pizza",
            address="New York, NY",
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
| `address` | string | no | US street address, ZIP code or "City, ST" to search around, e.g. "New York, NY" or "60601". Not needed when latitude and longitude are given. |
| `latitude` | number | no | Latitude of the search point, e.g. 40.7128. Use together with longitude instead of an address. |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `20`. |
| `longitude` | number | no | Longitude of the search point, e.g. -74.006. Use together with latitude instead of an address. |
| `order_method` | string | no | "delivery" for restaurants that deliver to the location, "pickup" for restaurants nearby offering pickup. Default: `delivery`. |
| `query` | string | no | Optional cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "tacos". Leave empty to list nearby restaurants. |

## Hotels.com Deals API

Scrape discounted hotel deals, member prices, ratings, and nightly rates from Hotels.com deal pages.

- API page: [https://dataguru.cc/apis/hotels-com-deals/](https://dataguru.cc/apis/hotels-com-deals/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/deals`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/hotels-com-deals](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/hotels-com-deals)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("hotels-com-deals")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `deal_type` | string | no | Deal category (last-minute, free-cancellation, deals) or full Hotels.com deals URL Default: `last-minute`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |

## Hotels.com Property Details API

Extract full hotel details, street address, coordinates, descriptions, languages, categorized amenities, highlights, nearby places, policies, room offers, and gallery photos from Hotels.com.

- API page: [https://dataguru.cc/apis/hotels-com-details/](https://dataguru.cc/apis/hotels-com-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/hotels-com-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/hotels-com-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD); defaults to 14 days ahead if omitted |
| `check_out` | string | no | Check-out date (YYYY-MM-DD); defaults to 16 days ahead if omitted |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |
| `target` | string | yes | Full Hotels.com hotel URL, ho-prefixed slug, or numeric hotel ID |

## Hotels.com Search API

Search hotels and stays on Hotels.com with nightly prices, total stay rates, ratings, and popular filters.

- API page: [https://dataguru.cc/apis/hotels-com-search/](https://dataguru.cc/apis/hotels-com-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/hotels-com-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/hotels-com-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "hotels-com-search",
            destination="Dubai",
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
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City, destination, or Hotels.com search URL, e.g. Dubai |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |

## Kayak Car Rentals API

Scrape car rental deals, vehicle class comparisons, agency reviews, and branches from Kayak.

- API page: [https://dataguru.cc/apis/kayak-cars/](https://dataguru.cc/apis/kayak-cars/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/cars`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/kayak-cars](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-cars)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "kayak-cars",
            location="LAX",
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
| `location` | string | yes | City name, airport IATA code, or Kayak .cars.ksp URL |

## Kayak Flight Details API

Retrieve route details, direct carriers, airline deals, layover insights, and contacts from Kayak.

- API page: [https://dataguru.cc/apis/kayak-flight-details/](https://dataguru.cc/apis/kayak-flight-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/flights/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/kayak-flight-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-flight-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "kayak-flight-details",
            origin="JFK",
            destination="LAX",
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
| `airline_query` | string | no | Airline name filter Default: `Emirates`. |
| `destination` | string | no | Arrival airport IATA code or city name |
| `origin` | string | yes | Departure airport IATA code or city name |

## Kayak Flight Search API

Search flight routes, deals, prices, trends, and schedules on Kayak.

- API page: [https://dataguru.cc/apis/kayak-flights-search/](https://dataguru.cc/apis/kayak-flights-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/flights/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/kayak-flights-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-flights-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "kayak-flights-search",
            origin="JFK",
            destination="LAX",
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
| `destination` | string | no | Arrival airport IATA code or city name |
| `origin` | string | yes | Departure airport IATA code, city name, or Kayak route URL |

## Kayak Stay Details API

Retrieve hotel rooms, amenities, guest reviews, nearby attractions, and policies from Kayak.

- API page: [https://dataguru.cc/apis/kayak-stay-details/](https://dataguru.cc/apis/kayak-stay-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/stays/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/kayak-stay-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-stay-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `hotel_url` | string | yes | Full Kayak hotel .ksp URL |

## Kayak Stays Search API

Search hotels and stays, nightly rates, ratings, filters, and seasonal prices on Kayak.

- API page: [https://dataguru.cc/apis/kayak-stays-search/](https://dataguru.cc/apis/kayak-stays-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/stays/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/kayak-stays-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/kayak-stays-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "kayak-stays-search",
            location="New York",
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
| `location` | string | yes | City name, airport IATA code, or Kayak .hotel.ksp URL |

## OpenTable Restaurant Details API

Get an OpenTable restaurant from its URL, including cuisine, price band, detailed diner ratings, review summary, recent reviews, address and coordinates, contact details, hours, dress code, amenities, menus, experiences, popular dishes, photos, private dining and FAQs.

- API page: [https://dataguru.cc/apis/opentable-restaurant-details/](https://dataguru.cc/apis/opentable-restaurant-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/opentable/restaurants/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/opentable-restaurant-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/opentable-restaurant-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "opentable-restaurant-details",
            restaurant_url="https://www.opentable.com/r/the-original-ivy-west-end-london",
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
| `restaurant_url` | string | yes | Full OpenTable restaurant URL (e.g. https://www.opentable.com/r/the-original-ivy-west-end-london). |

## OpenTable Restaurant Search API

Search OpenTable restaurants by cuisine, name or keyword in a city and get matching restaurants with cuisine, price band, diner ratings, review counts, neighborhood, address, coordinates, phone, photos and takeout options.

- API page: [https://dataguru.cc/apis/opentable-restaurant-search/](https://dataguru.cc/apis/opentable-restaurant-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/opentable/restaurants/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/opentable-restaurant-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/opentable-restaurant-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "opentable-restaurant-search",
            query="italian new york",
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
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `50`. |
| `query` | string | yes | What to search for, including the city, e.g. "italian new york", "steakhouse chicago" or "London". |

## Resy Restaurant Details API

Get a Resy restaurant from its URL, including cuisine, price band, rating, descriptions and booking notes, address and coordinates, phone, website, social links, party sizes, guides it features in, photos and the open reservation times for a date and party size.

- API page: [https://dataguru.cc/apis/resy-restaurant-details/](https://dataguru.cc/apis/resy-restaurant-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/resy/restaurants/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/resy-restaurant-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/resy-restaurant-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "resy-restaurant-details",
            restaurant_url="https://resy.com/cities/new-york-ny/venues/crazy-pizza",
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
| `date` | string | no | Date to check open reservation times for, YYYY-MM-DD (default today at the restaurant). |
| `party_size` | integer | no | Number of guests for the reservation times (1-20, default 2). |
| `restaurant_url` | string | yes | Full Resy restaurant URL (e.g. https://resy.com/cities/new-york-ny/venues/crazy-pizza). |

## Resy Restaurant Search API

Search Resy restaurants in a city, optionally by cuisine, name or keyword, and get matching restaurants with cuisine, price band, ratings, neighborhood, coordinates, phone, photos and the open reservation times for a date and party size.

- API page: [https://dataguru.cc/apis/resy-restaurant-search/](https://dataguru.cc/apis/resy-restaurant-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/resy/restaurants/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/resy-restaurant-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/resy-restaurant-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "resy-restaurant-search",
            query="pizza",
            city="new-york-ny",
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
| `city` | string | no | Resy city as a code ("ny", "la", "chi"), city slug ("new-york-ny") or name ("Miami"). Default ny. |
| `date` | string | no | Date to check open reservation times for, YYYY-MM-DD (default today in the city). |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `20`. |
| `party_size` | integer | no | Number of guests for the reservation times (1-20, default 2). |
| `query` | string | no | Optional cuisine, restaurant name or keyword, e.g. "italian" or "sushi". Leave empty to list restaurants in the city. |

## Skyscanner Car Service & Airport Transfers API

Scrape airport car hire, pick-and-drop transfer options, vehicle models, daily rental rates, and providers from Skyscanner.

- API page: [https://dataguru.cc/apis/skyscanner-car-service/](https://dataguru.cc/apis/skyscanner-car-service/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/car-service`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/skyscanner-car-service](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/skyscanner-car-service)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "skyscanner-car-service",
            location="JFK",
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
| `location` | string | yes | Airport IATA code or city name for airport pick-up/drop-off, e.g. JFK, LHR, Dubai |

## Skyscanner Flight Details API

Retrieve detailed flight itineraries, route duration, direct operating airlines, and airline contact details on Skyscanner.

- API page: [https://dataguru.cc/apis/skyscanner-flight-details/](https://dataguru.cc/apis/skyscanner-flight-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/flights/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/skyscanner-flight-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/skyscanner-flight-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "skyscanner-flight-details",
            destination="LHR",
            origin="DXB",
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
| `airline_query` | string | no | Airline name or flight query, e.g. Emirates, British Airways Default: `Emirates`. |
| `destination` | string | yes | Destination airport IATA code or city name, e.g. LHR, JFK |
| `origin` | string | yes | Departure airport IATA code or city name, e.g. DXB, LHR |

## Skyscanner Flight Search API

Search flights between origin and destination on Skyscanner with prices, route statistics, airlines, and schedules.

- API page: [https://dataguru.cc/apis/skyscanner-flights-search/](https://dataguru.cc/apis/skyscanner-flights-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/flights/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/skyscanner-flights-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/skyscanner-flights-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "skyscanner-flights-search",
            destination="JFK",
            origin="DXB",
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
| `destination` | string | yes | Destination airport IATA code or city name, e.g. JFK, LHR, Dubai |
| `origin` | string | yes | Departure airport IATA code or city name, e.g. DXB, LHR, London |

## TripAdvisor Attraction Details API

Get a TripAdvisor attraction from its URL, including rating, review count, ranking, awards, description, address and coordinates, contact details, opening hours, suggested duration, recent reviews, tickets and tours, and nearby places.

- API page: [https://dataguru.cc/apis/tripadvisor-attraction-details/](https://dataguru.cc/apis/tripadvisor-attraction-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tripadvisor/attractions/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/tripadvisor-attraction-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/tripadvisor-attraction-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "tripadvisor-attraction-details",
            attraction_url="https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html",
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
| `attraction_url` | string | yes | Full TripAdvisor attraction URL (e.g. https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |

## TripAdvisor Attraction Search API

Search TripAdvisor for a destination and get its ranked things to do with traveler ratings, review counts, categories, neighborhoods, ticket prices, descriptions and photos.

- API page: [https://dataguru.cc/apis/tripadvisor-attraction-search/](https://dataguru.cc/apis/tripadvisor-attraction-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tripadvisor/attractions/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/travel/tripadvisor-attraction-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/tripadvisor-attraction-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "tripadvisor-attraction-search",
            query="Singapore",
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
| `limit` | integer | no | Maximum number of attractions to return (1-90). Default: `30`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore" or "Paris, France", or a TripAdvisor Things to Do URL. |

## Uber Eats Restaurant Details API

Get an Uber Eats restaurant from its URL, including cuisines, rating and review count, price level, address and coordinates, phone, opening hours, ordering status, dining modes, photos, the full menu with prices, descriptions and photos, and recent reviews.

- API page: [https://dataguru.cc/apis/ubereats-restaurant-details/](https://dataguru.cc/apis/ubereats-restaurant-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/ubereats/restaurants/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/ubereats-restaurant-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/ubereats-restaurant-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "ubereats-restaurant-details",
            restaurant_url="https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw",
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
| `restaurant_url` | string | yes | Full Uber Eats store URL (e.g. https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw). |

## Uber Eats Restaurant Search API

Search Uber Eats restaurants and shops for a cuisine, dish or name at a US address or city, with ratings, review counts, delivery time estimates, open status, badges, coordinates and images.

- API page: [https://dataguru.cc/apis/ubereats-restaurant-search/](https://dataguru.cc/apis/ubereats-restaurant-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/ubereats/restaurants/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/ubereats-restaurant-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/ubereats-restaurant-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "ubereats-restaurant-search",
            address="1 Market St, San Francisco, CA",
            query="pizza",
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
| `address` | string | yes | US delivery address or city, e.g. "1 Market St, San Francisco, CA" or "Austin, TX". Coordinates ("30.2672,-97.7431") and Uber Eats feed URLs also work. |
| `limit` | integer | no | Maximum number of restaurants to return (1-50). Default: `50`. |
| `query` | string | yes | Cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "Chipotle". |

## Vrbo Pricing & Availability API

Get live rental rate quotes, cleaning fees, service fees, and date availability from Vrbo.

- API page: [https://dataguru.cc/apis/vrbo-pricing-availability/](https://dataguru.cc/apis/vrbo-pricing-availability/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/pricing-availability`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/vrbo-pricing-availability](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/vrbo-pricing-availability)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `target` | string | yes | Destination or property ID |

## Vrbo Property Details API

Extract Vrbo rental property details, amenities, host badge, house rules, and room configurations.

- API page: [https://dataguru.cc/apis/vrbo-details/](https://dataguru.cc/apis/vrbo-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/travel/vrbo-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/vrbo-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Vrbo property URL or property ID |

## Vrbo Vacation Rentals Search API

Search vacation rentals, beach houses, and cabins on Vrbo with pricing and photos.

- API page: [https://dataguru.cc/apis/vrbo-search/](https://dataguru.cc/apis/vrbo-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/travel/vrbo-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/vrbo-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "vrbo-search",
            destination="Miami",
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
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City, destination, or region, e.g. Miami Beach |

## Yelp Business & Restaurant Details API

Extract full Yelp business details including address, coordinates, phone, website, menu link, hours, categories, price range, amenities, and photos.

- API page: [https://dataguru.cc/apis/yelp-details/](https://dataguru.cc/apis/yelp-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/details`
- Price: $0.0015 per successful request ($1.50 per 1,000)
- Example: [examples/travel/yelp-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/yelp-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `target` | string | yes | Yelp business slug (e.g. sightglass-coffee-san-francisco-7) or full Yelp business URL |

## Yelp Business Search API

Search local businesses and restaurants on Yelp by keyword and location, extracting names, ratings, review counts, price tiers, categories, status, snippets and photos from the first page of results.

- API page: [https://dataguru.cc/apis/yelp-search/](https://dataguru.cc/apis/yelp-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/search`
- Price: $0.014 per successful request ($14.00 per 1,000)
- Example: [examples/travel/yelp-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/yelp-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "yelp-search",
            query="pizza",
            location="New York, NY",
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
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `location` | string | no | City, neighborhood, or ZIP code (e.g. San Francisco, CA) |
| `query` | string | yes | Search term (e.g. coffee, pizza) or full Yelp search URL |

## Yelp Reviews & Owner Replies API

Extract Yelp user reviews, ratings, dates, reviewer stats, review highlights, and business owner replies.

- API page: [https://dataguru.cc/apis/yelp-reviews/](https://dataguru.cc/apis/yelp-reviews/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/reviews`
- Price: $0.005 per successful request ($5.00 per 1,000)
- Example: [examples/travel/yelp-reviews](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/travel/yelp-reviews)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "yelp-reviews",
            target="sightglass-coffee-san-francisco-7",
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
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `sort_by` | string | no | Sort order, relevance_desc (default), date_desc, date_asc, rating_desc, rating_asc or elites_desc |
| `start` | integer | no | Offset of the first review, in steps of 10 (0, 10, 20, ...) Default: `0`. |
| `target` | string | yes | Yelp business slug or business URL (e.g. sightglass-coffee-san-francisco-7). A not_recommended_reviews URL returns Yelp's filtered reviews instead |
