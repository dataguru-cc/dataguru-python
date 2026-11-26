# Skyscanner Flight Details API: Python example

Retrieve detailed flight itineraries, route duration, direct operating airlines, and airline contact details on Skyscanner.

A working Python example for the DataGuru **Skyscanner Flight Details API**, a Skyscanner scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/skyscanner-flight-details/
- Documentation: https://dataguru.cc/documentation/skyscanner-flight-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/flights/details`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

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
| `airline_query` | string | no | Airline name or flight query, e.g. Emirates, British Airways Default: `Emirates`. |
| `destination` | string | yes | Destination airport IATA code or city name, e.g. LHR, JFK |
| `origin` | string | yes | Departure airport IATA code or city name, e.g. DXB, LHR |

## Response

Top-level fields: `query`, `origin`, `destination`, `heading`, `url`, `route_stats`, `direct_airlines`, `total_matched`, `primary_flight`, `booking_contact`, `matched_flights`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "origin": "string",
  "destination": "string",
  "heading": "string",
  "url": "https://example.com/...",
  "route_stats": {
    "cheapest_flight_found": "string",
    "cheapest_month_to_fly": "string",
    "average_flight_time": "string",
    "most_popular_airline": "string",
    "average_flights_per_week": "string"
  },
  "direct_airlines": [
    "string"
  ],
  "total_matched": 0,
  "primary_flight": {
    "airline": "string",
    "price": "string",
    "departure_date": "2026-01-01T12:00:00Z",
    "stops": "string",
    "outbound": "string",
    "booking_url": "https://example.com/..."
  },
  "booking_contact": {
    "airline": "string",
    "official_website": "https://example.com/...",
    "booking_url": "https://example.com/...",
    "customer_support": "string"
  },
  "matched_flights": [
    {
      "airline": "string",
      "price": "string",
      "departure_date": "2026-01-01T12:00:00Z",
      "stops": "string",
      "outbound": "string",
      "booking_url": "https://example.com/..."
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Skyscanner Flight Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/skyscanner/flights/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "LHR", "origin": "DXB"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
