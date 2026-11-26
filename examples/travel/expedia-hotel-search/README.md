# Expedia Hotel Search API: Python example

Search Expedia for a destination and stay dates and get matching properties with nightly and total prices, guest ratings, review counts, neighborhoods, amenity highlights, refund options and photos.

A working Python example for the DataGuru **Expedia Hotel Search API**, a Expedia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/expedia-hotel-search/
- Documentation: https://dataguru.cc/documentation/expedia-hotel-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/expedia/hotels/search`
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
| `adults` | integer | no | Number of adult guests in one room (default 2). |
| `checkin` | string | no | Check-in date (YYYY-MM-DD). Defaults to 14 days from today. |
| `checkout` | string | no | Checkout date (YYYY-MM-DD). Defaults to one night after check-in; stays up to 28 nights. |
| `limit` | integer | no | Maximum number of properties to return (1-100). Default: `50`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore", "Paris, France" or "Times Square, New York". |

## Response

Top-level fields: `search_parameters`, `destination`, `heading`, `results_summary`, `total_results`, `returned_results`, `time_taken`, `properties`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_parameters": {
    "query": "string",
    "checkin": "string",
    "checkout": "string",
    "nights": 0,
    "adults": 0,
    "location": "string",
    "limit": 0,
    "url": "https://example.com/..."
  },
  "destination": {
    "name": "string",
    "region_id": "1234567890"
  },
  "heading": "string",
  "results_summary": "string",
  "total_results": 0,
  "returned_results": 0,
  "time_taken": 0.0,
  "properties": [
    {
      "position": 0,
      "hotel_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "neighborhood": "string",
      "review_score": 0.0,
      "review_score_max": 0,
      "review_score_word": "string",
      "review_count": 0,
      "summary": "string",
      "amenities": [
        "string"
      ],
      "price": {
        "per_night": 0.0,
        "per_night_formatted": "string",
        "total": 0.0,
        "total_formatted": "string",
        "original_total": 0.0,
        "original_total_formatted": "string",
        "discount": "string",
        "currency": "USD",
        "taxes_and_fees_included": false,
        "messages": [
          "string"
        ]
      },
      "rooms_left": 0,
      "refund_options": [
        "string"
      ],
      "badges": [
        "string"
      ],
      "sponsored": false,
      "photos": [
        "string"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Expedia Hotel Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/expedia/hotels/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Singapore"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
