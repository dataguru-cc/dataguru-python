# Kayak Flight Search API: Python example

Search flight routes, deals, prices, trends, and schedules on Kayak.

A working Python example for the DataGuru **Kayak Flight Search API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-flights-search/
- Documentation: https://dataguru.cc/documentation/kayak-flights-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/flights/search`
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
| `destination` | string | no | Arrival airport IATA code or city name |
| `origin` | string | yes | Departure airport IATA code, city name, or Kayak route URL |

## Response

Top-level fields: `origin`, `destination`, `url`, `canonical_url`, `title`, `heading`, `base_offer`, `cheapest_summary`, `route_stats`, `total_deals`, `deals`, `structured_flights`, `trends_and_insights`, `related_links`, `faqs`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "origin": "string",
  "destination": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "title": "string",
  "heading": "string",
  "base_offer": {
    "name": "string",
    "lowest_price": 0.0,
    "currency": "USD",
    "url": "https://example.com/..."
  },
  "cheapest_summary": {},
  "route_stats": {},
  "total_deals": 0,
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
    {}
  ],
  "trends_and_insights": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "related_links": {
    "hotels": [
      "string"
    ],
    "cars": [
      "string"
    ],
    "direct_routes": [
      "string"
    ]
  },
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
