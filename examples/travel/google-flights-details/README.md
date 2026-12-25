# Google Flights Details API: Python example

Get specific flight details, airline contacts, emissions, and layover schedules on Google Flights.

A working Python example for the DataGuru **Google Flights Details API**, a Google Flights scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-flights-details/
- Documentation: https://dataguru.cc/documentation/google-flights-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google-flights/details`
- Price: $0.0063 per successful request ($6.30 per 1,000). New accounts get $1.00 of free credit.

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
| `date` | string | no | Departure date (YYYY-MM-DD or today) Default: `today`. |
| `destination` | string | yes | Arrival city or airport code |
| `flight_or_airline` | string | yes | Airline name or flight identifier, e.g. Emirates |
| `origin` | string | yes | Departure city or airport code |

## Response

Top-level fields: `flight_query`, `origin`, `origin_hub`, `destination`, `destination_hub`, `date`, `url`, `total_matched`, `message`, `flight_details`, `matched_flights`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "flight_query": "Emirates",
  "origin": "Islamabad",
  "origin_hub": "ISB",
  "destination": "Dubai",
  "destination_hub": "DXB",
  "date": "2026-12-16",
  "url": "https://www.google.com/travel/flights?q=Emirates+flights+to+DXB+from+ISB+2026-12-16&hl=en&gl=us&curr=USD",
  "total_matched": 0,
  "flight_details": null,
  "matched_flights": [],
  "message": "There are no available flights for 2026-12-16.",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Flights Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google-flights/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"flight_or_airline": "Emirates", "origin": "Islamabad", "destination": "Dubai"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
