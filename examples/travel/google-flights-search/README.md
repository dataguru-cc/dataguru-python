# Google Flights Search API: Python example

Search flights between origin and destination on Google Flights with prices, airlines, schedules, and duration.

A working Python example for the DataGuru **Google Flights Search API**, a Google Flights scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-flights-search/
- Documentation: https://dataguru.cc/documentation/google-flights-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google-flights/search`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `date` | string | no | Flight departure date (YYYY-MM-DD or today/tomorrow) Default: `today`. |
| `destination` | string | yes | Arrival city or IATA airport code, e.g. Dubai, DXB, LHR |
| `origin` | string | yes | Departure city or IATA airport code, e.g. Islamabad, ISB, JFK |

## Response

Top-level fields: `origin`, `origin_hub`, `destination`, `destination_hub`, `date`, `url`, `total_flights`, `message`, `flights`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "origin": "string",
  "origin_hub": "string",
  "destination": "string",
  "destination_hub": "string",
  "date": "2026-01-01T12:00:00Z",
  "url": "https://example.com/...",
  "total_flights": 0,
  "message": "string",
  "flights": [
    {
      "airline": "string",
      "price": "string",
      "departure_airport": "string",
      "departure_iata": "string",
      "departure_time": "string",
      "departure_date": "2026-01-01T12:00:00Z",
      "arrival_airport": "string",
      "arrival_iata": "string",
      "arrival_time": "string",
      "arrival_date": "2026-01-01T12:00:00Z",
      "duration": "string",
      "stops": "string",
      "layovers": [
        "string"
      ],
      "delay": "string",
      "emissions": "string",
      "summary": "string",
      "booking_contact": {
        "airline": "string",
        "official_website": "https://example.com/...",
        "booking_url": "https://example.com/...",
        "customer_support": "string"
      }
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Flights Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google-flights/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Dubai", "origin": "Islamabad"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
