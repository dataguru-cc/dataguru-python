# Skyscanner Car Service & Airport Transfers API: Python example

Scrape airport car hire, pick-and-drop transfer options, vehicle models, daily rental rates, and providers from Skyscanner.

A working Python example for the DataGuru **Skyscanner Car Service & Airport Transfers API**, a Skyscanner scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/skyscanner-car-service/
- Documentation: https://dataguru.cc/documentation/skyscanner-car-service/
- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/car-service`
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
| `location` | string | yes | Airport IATA code or city name for airport pick-up/drop-off, e.g. JFK, LHR, Dubai |

## Response

Top-level fields: `location`, `title`, `url`, `base_offer`, `airport_service_facts`, `available_vehicles`, `airport_pickup_spots`, `top_providers`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location": "string",
  "title": "string",
  "url": "https://example.com/...",
  "base_offer": {
    "name": "string",
    "lowest_price": 0.0,
    "currency": "USD"
  },
  "airport_service_facts": {
    "average_daily_price": "string",
    "most_popular_car": "string",
    "cheapest_price_found": "string",
    "cheapest_month_to_rent": "string",
    "most_popular_provider": "string",
    "best_time_to_book": "string"
  },
  "available_vehicles": [
    {
      "model": "string",
      "category": "string"
    }
  ],
  "airport_pickup_spots": [
    {
      "pickup_spot": "string",
      "price_per_day": "string",
      "url": "https://example.com/..."
    }
  ],
  "top_providers": [
    "string"
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Skyscanner Car Service & Airport Transfers",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/skyscanner/car-service" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "JFK"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
