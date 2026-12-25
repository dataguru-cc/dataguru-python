# Skyscanner Flight Search API: Python example

Search flights between origin and destination on Skyscanner with prices, route statistics, airlines, and schedules.

A working Python example for the DataGuru **Skyscanner Flight Search API**, a Skyscanner scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/skyscanner-flights-search/
- Documentation: https://dataguru.cc/documentation/skyscanner-flights-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/flights/search`
- Price: $0.0014 per successful request ($1.40 per 1,000). New accounts get $1.00 of free credit.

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
| `destination` | string | yes | Destination airport IATA code or city name, e.g. JFK, LHR, Dubai |
| `origin` | string | yes | Departure airport IATA code or city name, e.g. DXB, LHR, London |

## Response

Top-level fields: `origin`, `destination`, `heading`, `url`, `route_stats`, `total_flights`, `flights`, `alternative_airports`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "origin": "DXB",
  "destination": "JFK",
  "heading": "Cheap Flights from Dubai (DXB) to New York John F. Kennedy (JFK)",
  "url": "https://www.skyscanner.net/routes/dxb/jfk/",
  "route_stats": {
    "cheapest_flight_found": "£316",
    "cheapest_month_to_fly": "January",
    "average_flight_time": "14 hrs, 21 mins",
    "most_popular_airline": "Emirates",
    "average_flights_per_week": "18"
  },
  "operating_airlines": [
    "Emirates",
    "Ryanair",
    "easyJet",
    "British Airways",
    "Jet2"
  ],
  "total_flights": 16,
  "flights": [
    {
      "airline": "Jazeera Airways",
      "price": "£316",
      "departure_date": "Wed, 20 Jan",
      "stops": "1 stop",
      "outbound": "indirect flight with Jazeera Airways, departs from Dubai on Wed, 20 Jan, arriving in New York John F. Kennedy",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/JFK/20270120?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612072243%2AI%2ADXB%2AJFK%2A20270120%2Aeduk%2AJ9&pq_prevCurrency=GBP&pq_prevPrice=316"
    },
    {
      "airline": "Kuwait Airways",
      "price": "£348",
      "departure_date": "Fri, 24 Sep",
      "stops": "1 stop",
      "outbound": "indirect flight with Kuwait Airways, departs from Dubai on Fri, 24 Sep, arriving in New York John F. Kennedy",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/JFK/20270924?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612151055%2AI%2ADXB%2AJFK%2A20270924%2Akuwa%2AKU&pq_prevCurrency=GBP&pq_prevPrice=348"
    },
    {
      "airline": "Kuwait Airways",
      "price": "£348",
      "departure_date": "Tue, 15 Jun",
      "stops": "1 stop",
      "outbound": "indirect flight with Kuwait Airways, departs from Dubai on Tue, 15 Jun, arriving in New York John F. Kennedy",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/JFK/20270615?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612151054%2AI%2ADXB%2AJFK%2A20270615%2Akuwa%2AKU&pq_prevCurrency=GBP&pq_prevPrice=348"
    }
  ],
  "alternative_airports": [
    {
      "airport": "New York LaGuardia",
      "price": "£467",
      "url": "https://www.skyscanner.net/transport/flights/DXB/LGA/20270215?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612091738%2AI%2ADXB%2ALGA%2A20270215%2Askyp%2ARJ&pq_prevCurrency=GBP&pq_prevPrice=467"
    },
    {
      "airport": "New York Newark",
      "price": "£321",
      "url": "https://www.skyscanner.net/transport/flights/DXB/EWR/20270118?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612141826%2AI%2ADXB%2AEWR%2A20270118%2Aeduk%2AJ9&pq_prevCurrency=GBP&pq_prevPrice=321"
    },
    {
      "airport": "New York John F. Kennedy",
      "price": "£316",
      "url": "https://www.skyscanner.net/transport/flights/DXB/JFK/20270120?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612072243%2AI%2ADXB%2AJFK%2A20270120%2Aeduk%2AJ9&pq_prevCurrency=GBP&pq_prevPrice=316"
    }
  ],
  "travel_faqs": [
    "How much are return flights from Dubai to New York John F. Kennedy?",
    "How long does it take to fly from Dubai to New York John F. Kennedy?",
    "Which airlines fly direct from Dubai to New York John F. Kennedy?",
    "How many flights are there a week from Dubai to New York John F. Kennedy?",
    "When is the cheapest time to fly from Dubai to New York John F. Kennedy?"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Skyscanner Flight Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/skyscanner/flights/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "JFK", "origin": "DXB"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
