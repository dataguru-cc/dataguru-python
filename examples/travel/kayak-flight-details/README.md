# Kayak Flight Details API: Python example

Retrieve route details, direct carriers, airline deals, layover insights, and contacts from Kayak.

A working Python example for the DataGuru **Kayak Flight Details API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-flight-details/
- Documentation: https://dataguru.cc/documentation/kayak-flight-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/flights/details`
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
| `airline_query` | string | no | Airline name filter Default: `Emirates`. |
| `destination` | string | no | Arrival airport IATA code or city name |
| `origin` | string | yes | Departure airport IATA code or city name |

## Response

Top-level fields: `query`, `origin`, `destination`, `url`, `canonical_url`, `heading`, `route_stats`, `direct_airlines`, `airline_matched`, `total_deals`, `primary_flight`, `booking_contact`, `deals`, `structured_flights`, `layover_and_delay_insights`, `faqs`, `message`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "origin": "string",
  "destination": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "heading": "string",
  "route_stats": {},
  "direct_airlines": [
    "string"
  ],
  "airline_matched": false,
  "total_deals": 0,
  "primary_flight": {
    "deal_type": "string",
    "dates": "string",
    "airline": "string",
    "price": "string",
    "legs": [
      {
        "times": "string",
        "route": "string",
        "duration": "string",
        "stops": "string"
      }
    ]
  },
  "booking_contact": {
    "airline": "string",
    "official_website": "string",
    "booking_url": "https://example.com/...",
    "customer_support": "string"
  },
  "deals": [
    {
      "deal_type": "string",
      "dates": "string",
      "airline": "string",
      "price": "string",
      "legs": [
        {
          "times": "string",
          "route": "string",
          "duration": "string",
          "stops": "string"
        }
      ]
    }
  ],
  "structured_flights": [
    {
      "airline": "string",
      "departure_time": "string",
      "duration": "string",
      "origin_airport": "string",
      "origin_geo": {},
      "destination_airport": "string",
      "destination_geo": {},
      "price": 0.0,
      "currency": "USD"
    }
  ],
  "layover_and_delay_insights": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "message": "string",
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Flight Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/flights/details" \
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
