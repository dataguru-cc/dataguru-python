# Booking.com Hotel Search API: Python example

Search Booking.com for a destination and stay dates and get matching properties with prices for the stay, review scores, star ratings, locations, photos, room types and cancellation terms.

A working Python example for the DataGuru **Booking.com Hotel Search API**, a Booking.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/booking-hotel-search/
- Documentation: https://dataguru.cc/documentation/booking-hotel-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/search`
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
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Check-in date (YYYY-MM-DD). Defaults to 14 days from today. |
| `checkout` | string | no | Checkout date (YYYY-MM-DD). Defaults to one night after check-in; stays up to 30 nights. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `limit` | integer | no | Maximum number of properties to return (1-100). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore", "Paris" or "Times Square, New York". |
| `rooms` | integer | no | Number of rooms (default 1). |

## Response

Top-level fields: `search_parameters`, `destination`, `heading`, `total_results`, `returned_results`, `time_taken`, `properties`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_parameters": {
    "query": "string",
    "checkin": "string",
    "checkout": "string",
    "nights": 0,
    "adults": 0,
    "rooms": 0,
    "currency": "USD",
    "location": "string",
    "limit": 0,
    "url": "https://example.com/..."
  },
  "destination": {
    "name": "string",
    "breadcrumbs": [
      "string"
    ],
    "dest_id": "1234567890",
    "dest_type": "string"
  },
  "heading": "string",
  "total_results": 0,
  "returned_results": 0,
  "time_taken": 0.0,
  "properties": [
    {
      "position": 0,
      "hotel_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "property_type_id": 0,
      "star_rating": 0.0,
      "review_score": 0.0,
      "review_score_word": "string",
      "review_count": 0,
      "secondary_score": {
        "name": "string",
        "score": 0.0
      },
      "address": "string",
      "city": "string",
      "country_code": "string",
      "display_location": "string",
      "distance_from_center": "string",
      "public_transport": "string",
      "beach_distance": "string",
      "latitude": 0.0,
      "longitude": 0.0,
      "main_photo": "string",
      "price": {
        "total": 0.0,
        "total_formatted": "string",
        "per_night": 0.0,
        "per_night_formatted": "string",
        "currency": "USD",
        "original_total": 0.0,
        "original_total_formatted": "string",
        "excluded_charges": 0.0,
        "excluded_charges_formatted": "string",
        "hotel_currency_total": 0.0,
        "hotel_currency": "string",
        "discounts": [
          {
            "name": "string",
            "amount": "string"
          }
        ]
      },
      "rooms": [
        "string"
      ],
      "free_cancellation": false,
      "free_cancellation_until": "string",
      "no_prepayment": false,
      "meal_plan": "string",
      "availability_message": "string",
      "sold_out": false,
      "badges": [
        "string"
      ],
      "preferred_partner": false,
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Booking.com Hotel Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/booking/hotels/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Singapore"}'
```

## Related APIs

- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
