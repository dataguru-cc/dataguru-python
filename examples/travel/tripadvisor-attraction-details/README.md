# TripAdvisor Attraction Details API: Python example

Get a TripAdvisor attraction from its URL, including rating, review count, ranking, awards, description, address and coordinates, contact details, opening hours, suggested duration, recent reviews, tickets and tours, and nearby places.

A working Python example for the DataGuru **TripAdvisor Attraction Details API**, a TripAdvisor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tripadvisor-attraction-details/
- Documentation: https://dataguru.cc/documentation/tripadvisor-attraction-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tripadvisor/attractions/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `attraction_url` | string | yes | Full TripAdvisor attraction URL (e.g. https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |

## Response

Top-level fields: `location_id`, `geo_id`, `name`, `url`, `rating`, `review_count`, `ranking`, `ranking_position`, `award`, `description`, `address`, `neighborhood`, `neighborhood_description`, `latitude`, `longitude`, `phone`, `website`, `opening_hours`, `opening_hours_summary`, `open_now`, `duration`, `breadcrumbs`, `images`, `photo_count`, `reviews`, `tickets_and_tours`, `nearby`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location_id": "1234567890",
  "geo_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "rating": 0.0,
  "review_count": 0,
  "ranking": "string",
  "ranking_position": 0,
  "award": "string",
  "description": "string",
  "address": {
    "full": "string",
    "street": "string",
    "postal_code": "string",
    "country": "string"
  },
  "neighborhood": "string",
  "neighborhood_description": "string",
  "latitude": 0.0,
  "longitude": 0.0,
  "phone": "string",
  "website": "string",
  "opening_hours": [
    {
      "day": "string",
      "hours": [
        "string"
      ]
    }
  ],
  "opening_hours_summary": "string",
  "open_now": false,
  "duration": "string",
  "breadcrumbs": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "images": [
    "string"
  ],
  "photo_count": 0,
  "reviews": [
    {
      "review_id": "1234567890",
      "title": "string",
      "text": "string",
      "rating": 0.0,
      "author": "string",
      "author_location": "string",
      "author_contributions": 0,
      "visit_date": "2026-01-01T12:00:00Z",
      "trip_type": "string",
      "written_date": "2026-01-01T12:00:00Z",
      "helpful_votes": 0,
      "url": "https://example.com/..."
    }
  ],
  "tickets_and_tours": [
    {
      "title": "string",
      "url": "https://example.com/...",
      "price_from": 0.0,
      "original_price": 0.0,
      "currency": "USD",
      "duration": "string",
      "info": "string",
      "review_count": 0,
      "free_cancellation": false,
      "labels": [
        "string"
      ],
      "image": "string"
    }
  ],
  "nearby": [
    {
      "type": "restaurant",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "review_count": 0,
      "distance": "string",
      "categories": [
        "string"
      ],
      "image": "string"
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TripAdvisor Attraction Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tripadvisor/attractions/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"attraction_url": "https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
