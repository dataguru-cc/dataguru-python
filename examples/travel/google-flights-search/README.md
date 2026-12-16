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
  "origin": "Islamabad",
  "origin_hub": "ISB",
  "destination": "Dubai",
  "destination_hub": "DXB",
  "date": "2026-12-16",
  "url": "https://www.google.com/travel/flights?q=Flights+to+DXB+from+ISB+2026-12-16&hl=en&gl=us&curr=USD",
  "total_flights": 5,
  "flights": [
    {
      "summary": "From 411 US dollars round trip total. Nonstop flight with Airblue. Leaves Islamabad International Airport at 12:40 AM on Wednesday, December 16 and arrives at Dubai International Airport at 3:25 AM on Wednesday, December 16. Total duration 3 hr 45 min.",
      "price": "411 US dollars",
      "stops": "Nonstop",
      "airline": "Airblue",
      "departure_airport": "Islamabad International Airport",
      "departure_time": "12:40 AM",
      "departure_date": "Wednesday, December 16",
      "arrival_airport": "Dubai International Airport",
      "arrival_time": "3:25 AM",
      "arrival_date": "Wednesday, December 16",
      "duration": "3 hr 45 min",
      "delay": "On time",
      "layovers": [],
      "emissions": "159 kilograms. -27% emissions",
      "departure_iata": "ISB",
      "arrival_iata": "DXB",
      "booking_contact": {
        "airline": "Airblue",
        "official_website": "https://www.airblue.com",
        "booking_url": "https://www.airblue.com/bookings",
        "customer_support": "+92 (51) 111-247-258"
      }
    },
    {
      "summary": "From 416 US dollars round trip total. Nonstop flight with Air Sial. Leaves Islamabad International Airport at 12:10 PM on Wednesday, December 16 and arrives at Dubai International Airport at 2:55 PM on Wednesday, December 16. Total duration 3 hr 45 min.",
      "price": "416 US dollars",
      "stops": "Nonstop",
      "airline": "Air Sial",
      "departure_airport": "Islamabad International Airport",
      "departure_time": "12:10 PM",
      "departure_date": "Wednesday, December 16",
      "arrival_airport": "Dubai International Airport",
      "arrival_time": "2:55 PM",
      "arrival_date": "Wednesday, December 16",
      "duration": "3 hr 45 min",
      "delay": "On time",
      "layovers": [],
      "emissions": "203 kilograms. -7% emissions",
      "departure_iata": "ISB",
      "arrival_iata": "DXB",
      "booking_contact": {
        "airline": "Air Sial",
        "official_website": "https://www.airsial.com",
        "booking_url": "https://www.airsial.com",
        "customer_support": "+92 (21) 111-247-742"
      }
    },
    {
      "summary": "From 696 US dollars round trip total. 1 stop flight with SalamAir and Oman Air. Leaves Islamabad International Airport at 4:05 AM on Wednesday, December 16 and arrives at Dubai International Airport at 10:00 AM on Wednesday, December 16. Total duration 6 hr 55 min.  Layover (1 of 1) is a 2 hr 30 min layover at Muscat International Airport in Muscat.",
      "price": "696 US dollars",
      "stops": "1 stop",
      "airline": "SalamAir and Oman Air",
      "departure_airport": "Islamabad International Airport",
      "departure_time": "4:05 AM",
      "departure_date": "Wednesday, December 16",
      "arrival_airport": "Dubai International Airport",
      "arrival_time": "10:00 AM",
      "arrival_date": "Wednesday, December 16",
      "duration": "6 hr 55 min",
      "delay": "On time",
      "layovers": [
        "2 hr 30 min layover at Muscat International Airport in Muscat"
      ],
      "emissions": "219 kilograms. Average emissions",
      "departure_iata": "ISB",
      "arrival_iata": "DXB",
      "booking_contact": {
        "airline": "SalamAir",
        "official_website": "https://www.salamair.com",
        "booking_url": "https://www.salamair.com",
        "customer_support": "+968 2427 2222"
      }
    }
  ],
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
