# Kayak Flight Search API: Python example

Search flight routes, deals, prices, trends, and schedules on Kayak.

A working Python example for the DataGuru **Kayak Flight Search API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-flights-search/
- Documentation: https://dataguru.cc/documentation/kayak-flights-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/flights/search`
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
| `destination` | string | no | Arrival airport IATA code or city name |
| `origin` | string | yes | Departure airport IATA code, city name, or Kayak route URL |

## Response

Top-level fields: `origin`, `destination`, `url`, `canonical_url`, `title`, `heading`, `base_offer`, `cheapest_summary`, `route_stats`, `total_deals`, `deals`, `structured_flights`, `trends_and_insights`, `related_links`, `faqs`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "origin": "JFK",
  "destination": "LAX",
  "url": "https://www.kayak.com/flight-routes/JFK/LAX",
  "canonical_url": "https://www.kayak.com/flight-routes/New-York-John-F-Kennedy-Intl-JFK/Los-Angeles-LAX",
  "title": "$179 CHEAP FLIGHTS from New York JFK to Los Angeles (JFK - LAX) | KAYAK",
  "heading": "$179 - Find Cheap Flights from New York John F Kennedy Airport to Los Angeles - Compare and Save",
  "base_offer": {},
  "cheapest_summary": {
    "cheapest_round_trip": [
      "$342",
      "Typical prices: $349-$568",
      "American Airlines",
      "Sat 1/13",
      "Fri 2/23"
    ],
    "nonstop_flights": [
      "Every day",
      "You can fly direct with",
      "JetBlue, American Airlines and Delta",
      ". Average duration is",
      "6h 25m"
    ]
  },
  "route_stats": {
    "low_season": "October",
    "high_season": "July",
    "cheapest_flight": "$179"
  },
  "total_deals": 0,
  "deals": [],
  "structured_flights": [
    {
      "departure_time": "21:30",
      "duration": "6h 28m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_iata": "JFK",
      "destination_airport": "Los Angeles",
      "destination_iata": "LAX",
      "airline": "American Airlines",
      "airline_iata": "AA",
      "price": 342,
      "currency": "USD"
    },
    {
      "departure_time": "09:10",
      "duration": "6h 21m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_iata": "JFK",
      "destination_airport": "Los Angeles",
      "destination_iata": "LAX",
      "airline": "American Airlines",
      "airline_iata": "AA",
      "price": 342,
      "currency": "USD"
    },
    {
      "departure_time": "06:00",
      "duration": "6h 22m",
      "origin_airport": "New York John F Kennedy Intl",
      "origin_iata": "JFK",
      "destination_airport": "Los Angeles",
      "destination_iata": "LAX",
      "airline": "JetBlue",
      "airline_iata": "B6",
      "price": 342,
      "currency": "USD"
    }
  ],
  "trends_and_insights": [
    {
      "question": "How much is a round-trip flight from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "This analysis is based on the cheapest round-trip price found on KAYAK in the last 12 months by searching for a flight from New York John F Kennedy Intl Airport to Los Angeles departing in january. Round-trip flights from New York John F Kennedy Intl Airport to Los Angeles typically range from $349 to $568. The lowest price found in the past 5 days was $342, on American Airlines."
    },
    {
      "question": "What's the cheapest day of the week to fly from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "Based on deals KAYAK users found in the last 12 months, Tuesday is the cheapest day of the week to fly from New York John F Kennedy Intl Airport to Los Angeles. It’s 3% cheaper than the average day, while Sunday is the most expensive, with prices 18% higher."
    },
    {
      "question": "What’s the cheapest month to fly from New York John F Kennedy Intl Airport to Los Angeles?",
      "answer": "KAYAK internal proprietary data takes all prices for each month over the last 12 months for round-trip flights from New York John F Kennedy Intl Airport to Los Angeles, removes the top 0.1% to account for outliers and then takes the median of all values for each month. •January is the cheapest month to fly from New York John F Kennedy Intl Airport to Los Angeles at $338 round-trip. •December…"
    }
  ],
  "related_links": {
    "hotels": [
      "https://www.kayak.com/Los-Angeles-Hotels.16078.hotel.ksp"
    ],
    "cars": [
      "https://www.kayak.com/Cheap-Los-Angeles-Car-Rentals.16078.cars.ksp"
    ],
    "direct_routes": [
      "https://www.kayak.com/flight-routes/New-York-John-F-Kennedy-Intl-JFK/Worldwide-000.direct.ksp",
      "https://www.kayak.com/flight-routes/United-States-US0/New-York-John-F-Kennedy-Intl-JFK.direct.ksp",
      "https://www.kayak.com/flight-routes/Los-Angeles-LAX/Worldwide-000.direct.ksp",
      "https://www.kayak.com/flight-routes/United-States-US0/Los-Angeles-LAX.direct.ksp"
    ]
  },
  "faqs": [],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Flight Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/flights/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"origin": "JFK", "destination": "LAX"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
