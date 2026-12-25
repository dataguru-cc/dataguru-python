# Resy Restaurant Search API: Python example

Search Resy restaurants in a city, optionally by cuisine, name or keyword, and get matching restaurants with cuisine, price band, ratings, neighborhood, coordinates, phone, photos and the open reservation times for a date and party size.

A working Python example for the DataGuru **Resy Restaurant Search API**, a Resy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/resy-restaurant-search/
- Documentation: https://dataguru.cc/documentation/resy-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/resy/restaurants/search`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `city` | string | no | Resy city as a code ("ny", "la", "chi"), city slug ("new-york-ny") or name ("Miami"). Default ny. |
| `date` | string | no | Date to check open reservation times for, YYYY-MM-DD (default today in the city). |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `20`. |
| `party_size` | integer | no | Number of guests for the reservation times (1-20, default 2). |
| `query` | string | no | Optional cuisine, restaurant name or keyword, e.g. "italian" or "sushi". Leave empty to list restaurants in the city. |

## Response

Top-level fields: `query`, `city`, `date`, `party_size`, `total_results`, `results_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "pizza",
  "city": {
    "name": "New York",
    "code": "ny",
    "url_slug": "new-york-ny",
    "country_code": "US",
    "time_zone": "EST5EDT"
  },
  "date": "2026-12-15",
  "party_size": 2,
  "total_results": 82,
  "results_count": 20,
  "results": [
    {
      "id": 85342,
      "name": "Crazy Pizza",
      "url": "https://resy.com/cities/new-york-ny/venues/crazy-pizza",
      "url_slug": "crazy-pizza",
      "cuisine": [
        "Italian & Pizza"
      ],
      "price_range": "$$",
      "price_range_level": 2,
      "rating": 4.22,
      "rating_count": 602,
      "neighborhood": "SoHo",
      "locality": "New York",
      "region": "NY",
      "country": "United States",
      "city": "New York",
      "city_code": "ny",
      "latitude": 40.722183,
      "longitude": -73.997787,
      "distance_miles": 0.78,
      "phone": "+1 555-0100",
      "currency": "USD",
      "max_party_size": 8,
      "description": "Head here for dinner and a show … or a show with dinner? At Crazy Pizza, pizzaiolos spin enormous rounds of pie dough above their heads right in front of you. The spot boasts tons of locations across the world, but this marks the very first stateside outpost.",
      "collections": [
        "New York’s Best Pizza Spots",
        "Events"
      ],
      "images": [
        "https://image.resy.com/3/003/2/85342/fad28cd7ad549bd07cf185f76827979920febf96/jpg/640x360",
        "https://image.resy.com/3/003/2/85342/b89ff11d820284d3a718650a2ab3a35ec3669ec1/jpg/640x360",
        "https://image.resy.com/3/003/2/85342/0d39f1a493a9a6aaf47aecb35ece36ece7172835/jpg/640x360",
        "https://image.resy.com/3/003/2/85342/17390c821bc0d603cfd5ba5e49608e0c57a7e484/jpg/640x360",
        "https://image.resy.com/3/003/2/85342/1d4b6f1c458438eff39782c3f1565f1cc0fb0893/jpg/640x360"
      ],
      "available_times": [
        {
          "time": "12:00",
          "start": "2026-12-15 12:00:00",
          "end": "2026-12-15 13:30:00",
          "seating_type": "Bar"
        },
        {
          "time": "12:00",
          "start": "2026-12-15 12:00:00",
          "end": "2026-12-15 13:30:00",
          "seating_type": "Dining Room"
        }
      ],
      "available_times_count": 56
    },
    {
      "id": 97782,
      "name": "Angelo's Pizza",
      "url": "https://resy.com/cities/new-york-ny/venues/angelos-pizza",
      "url_slug": "angelos-pizza",
      "cuisine": [
        "Italian & Pizza"
      ],
      "price_range": "$",
      "price_range_level": 1,
      "rating": 4.75,
      "rating_count": 48,
      "neighborhood": "Midtown",
      "locality": "New York",
      "region": "NY",
      "country": "United States",
      "city": "New York",
      "city_code": "ny",
      "latitude": 40.76402,
      "longitude": -73.983322,
      "distance_miles": 3.74,
      "phone": "+1 555-0100",
      "currency": "USD",
      "max_party_size": 12,
      "description": "Coal-oven pies take center stage at this Midtown pizzeria, ideal for a pre- or post-show meal.",
      "collections": [
        "Book Tonight",
        "New on Resy"
      ],
      "images": [
        "https://image.resy.com/3/003/2/97782/cf4346f56b939f12a479baf3bc933615e307e8ae/jpg/640x360",
        "https://image.resy.com/3/003/2/97782/cf599e5fdd832060a50e0d1494c9b5932653c54a/jpg/640x360",
        "https://image.resy.com/3/003/2/97782/224e81e3e3bc74b16d4416cfea6576c45e78ef43/jpg/640x360",
        "https://image.resy.com/3/003/2/97782/fc648c25cc15c0baf61e444988727fb4e895f70c/jpg/640x360",
        "https://image.resy.com/3/003/2/97782/a3a955f0efca1612fbb3ce26acde08b51c211f3f/jpg/640x360"
      ],
      "available_times": [
        {
          "time": "16:00",
          "start": "2026-12-15 16:00:00",
          "end": "2026-12-15 17:30:00",
          "seating_type": "Dining Room"
        },
        {
          "time": "16:15",
          "start": "2026-12-15 16:15:00",
          "end": "2026-12-15 17:45:00",
          "seating_type": "Dining Room"
        }
      ],
      "available_times_count": 43
    },
    {
      "id": 59213,
      "name": "Kesté Pizza & Vino",
      "url": "https://resy.com/cities/new-york-ny/venues/keste-pizza-and-vino",
      "url_slug": "keste-pizza-and-vino",
      "cuisine": [
        "Italian & Pizza"
      ],
      "price_range": "$",
      "price_range_level": 1,
      "rating": 4.68,
      "rating_count": 1177,
      "neighborhood": "New York",
      "locality": "New York",
      "region": "NY",
      "country": "United States",
      "city": "New York",
      "city_code": "ny",
      "latitude": 40.709951,
      "longitude": -74.004969,
      "distance_miles": 0.2,
      "phone": "+1 555-0100",
      "currency": "USD",
      "max_party_size": 40,
      "description": "In a city known for its pizzerias, Kesté stands out. Chef-proprietor Roberto Caporuscio studied pizza-making in Naples, opened his first Kesté (the name is Neapolitan dialect for “this is it”) in Manhattan in 2009, and is U.S. president of Italy’s Pizza Academy Foundation — which makes sure that pizza is made right around the world. All his pies (which include gluten-free options) are…",
      "collections": [
        "Where to Dine with a Crew in New York",
        "New York’s Best Pizza Spots"
      ],
      "images": [
        "https://image.resy.com/3/003/2/59213/cca4463bbfd3d8be49b8330f3464bbd61f063c75/jpg/640x360",
        "https://image.resy.com/3/003/2/59213/e78a8180969a40eec01f9f7a492ddc98b3295d1f/jpg/640x360",
        "https://image.resy.com/3/003/2/59213/0cbfc73ec969ee55dcd77987efb30f2ce0685eb1/jpg/640x360",
        "https://image.resy.com/3/003/2/59213/a37979457ec6ffc23bddc446a362eed885e7f4a6/jpg/640x360",
        "https://image.resy.com/3/003/2/59213/ca140d65877f3d58e7ff60f367489f55533998b3/jpg/640x360"
      ],
      "available_times": [
        {
          "time": "11:00",
          "start": "2026-12-15 11:00:00",
          "end": "2026-12-15 12:30:00",
          "seating_type": "Dining Room"
        },
        {
          "time": "11:00",
          "start": "2026-12-15 11:00:00",
          "end": "2026-12-15 12:30:00",
          "seating_type": "Table"
        }
      ],
      "available_times_count": 101
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Resy Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/resy/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizza", "city": "new-york-ny"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
