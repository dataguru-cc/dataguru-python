# Skyscanner Car Service & Airport Transfers API: Python example

Scrape airport car hire, pick-and-drop transfer options, vehicle models, daily rental rates, and providers from Skyscanner.

A working Python example for the DataGuru **Skyscanner Car Service & Airport Transfers API**, a Skyscanner scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/skyscanner-car-service/
- Documentation: https://dataguru.cc/documentation/skyscanner-car-service/
- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/car-service`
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
| `location` | string | yes | Airport IATA code or city name for airport pick-up/drop-off, e.g. JFK, LHR, Dubai |

## Response

Top-level fields: `location`, `title`, `url`, `base_offer`, `airport_service_facts`, `available_vehicles`, `airport_pickup_spots`, `top_providers`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location": "JFK",
  "title": "New York John F. Kennedy Airport car hire",
  "url": "https://www.skyscanner.net/car-hire-from/jfk/",
  "base_offer": {
    "name": "New York John F. Kennedy Airport car hire",
    "lowest_price": 21,
    "currency": "GBP"
  },
  "airport_service_facts": {
    "average_daily_price": "£158",
    "most_popular_car": "Medium",
    "cheapest_price_found": "£21",
    "cheapest_month_to_rent": "February",
    "providers_at_new_york_john_f._kennedy_airport": "20",
    "most_popular_provider": "Budget",
    "best_time_to_book": "3 weeks before"
  },
  "available_vehicles": [
    {
      "model": "Volkswagen Taos",
      "category": "compact SUV"
    },
    {
      "model": "Toyota Corolla",
      "category": "intermediate"
    },
    {
      "model": "Mitsubishi Mirage",
      "category": "economy"
    }
  ],
  "airport_pickup_spots": [
    {
      "pickup_spot": "New York Newark Airport26",
      "price_per_day": "£35",
      "url": "https://www.skyscanner.net/car-hire-from/ewr/car-hire-from-new-york-newark-airport.html"
    },
    {
      "pickup_spot": "New York LaGuardia Airport26",
      "price_per_day": "£40",
      "url": "https://www.skyscanner.net/car-hire-from/lga/car-hire-from-new-york-laguardia-airport.html"
    }
  ],
  "top_providers": [
    "Budget",
    "Enterprise",
    "Hertz",
    "Avis",
    "Sixt"
  ],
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
