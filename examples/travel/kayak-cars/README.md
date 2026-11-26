# Kayak Car Rentals API: Python example

Scrape car rental deals, vehicle class comparisons, agency reviews, and branches from Kayak.

A working Python example for the DataGuru **Kayak Car Rentals API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-cars/
- Documentation: https://dataguru.cc/documentation/kayak-cars/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/cars`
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
| `location` | string | yes | City name, airport IATA code, or Kayak .cars.ksp URL |

## Response

Top-level fields: `location`, `url`, `canonical_url`, `heading`, `base_offer`, `market_stats`, `total_car_deals`, `car_deals`, `vehicle_type_comparison`, `insights_and_trends`, `total_agencies`, `rental_agencies`, `faqs`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "heading": "string",
  "base_offer": {
    "name": "string",
    "lowest_price": 0.0,
    "currency": "USD"
  },
  "market_stats": {},
  "total_car_deals": 0,
  "car_deals": [
    {
      "agency": "string",
      "vehicle_class": "string",
      "model": "string",
      "price_per_day": "string",
      "total_price": "string",
      "specs": [
        "string"
      ],
      "freebies": [
        "string"
      ],
      "rating": "string",
      "logo_url": "https://example.com/...",
      "booking_url": "https://example.com/..."
    }
  ],
  "vehicle_type_comparison": [
    {
      "type": "string",
      "price": "string",
      "popular_model": "string"
    }
  ],
  "insights_and_trends": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "total_agencies": 0,
  "rental_agencies": [
    {
      "name": "string",
      "rating_score": "string",
      "rating_label": "string",
      "review_summary": "string",
      "category_scores": {},
      "location_count": 0,
      "branches": [
        {
          "street": "string",
          "postal_code": "string",
          "city": "string",
          "country": "string",
          "telephone": "string"
        }
      ]
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Car Rentals",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/cars" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "LAX"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
