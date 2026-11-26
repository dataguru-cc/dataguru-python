# Kayak Stay Details API: Python example

Retrieve hotel rooms, amenities, guest reviews, nearby attractions, and policies from Kayak.

A working Python example for the DataGuru **Kayak Stay Details API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-stay-details/
- Documentation: https://dataguru.cc/documentation/kayak-stay-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/stays/details`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Kayak Stays Search](../../travel/kayak-stays-search/) to find a `hotel_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `hotel_url` | string | yes | Full Kayak hotel .ksp URL |

## Response

Top-level fields: `name`, `url`, `canonical_url`, `star_rating`, `address`, `telephone`, `price_range`, `geo`, `description`, `photos`, `room_deals`, `structured_rooms`, `amenities_count`, `amenities`, `reviews_summary`, `reviews`, `nearby_attractions`, `attractions_geo`, `policies`, `location_facts`, `seasonal_pricing`, `nearby_hotels`, `faqs`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "name": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "star_rating": "string",
  "address": "string",
  "telephone": "string",
  "price_range": "string",
  "geo": {
    "latitude": 0.0,
    "longitude": 0.0
  },
  "description": "string",
  "photos": [
    "string"
  ],
  "room_deals": [
    {}
  ],
  "structured_rooms": [
    {}
  ],
  "amenities_count": 0,
  "amenities": [
    "string"
  ],
  "reviews_summary": {
    "score": "string",
    "label": "string",
    "total_ratings": "string",
    "rating_breakdown": {},
    "ai_summary": "string",
    "category_scores": {}
  },
  "reviews": [
    {}
  ],
  "nearby_attractions": [
    {
      "name": "string",
      "distance": "string"
    }
  ],
  "attractions_geo": [
    {}
  ],
  "policies": {},
  "location_facts": {},
  "seasonal_pricing": {},
  "nearby_hotels": [
    {
      "name": "string",
      "url": "https://example.com/..."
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
    "endpoint": "Kayak Stay Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/stays/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hotel_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
