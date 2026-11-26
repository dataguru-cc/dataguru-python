# TripAdvisor Attraction Search API: Python example

Search TripAdvisor for a destination and get its ranked things to do with traveler ratings, review counts, categories, neighborhoods, ticket prices, descriptions and photos.

A working Python example for the DataGuru **TripAdvisor Attraction Search API**, a TripAdvisor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tripadvisor-attraction-search/
- Documentation: https://dataguru.cc/documentation/tripadvisor-attraction-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tripadvisor/attractions/search`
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
| `limit` | integer | no | Maximum number of attractions to return (1-90). Default: `30`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore" or "Paris, France", or a TripAdvisor Things to Do URL. |

## Response

Top-level fields: `query`, `destination`, `total_results`, `count`, `results`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "destination": {
    "geo_id": "1234567890",
    "name": "string",
    "title": "string",
    "latitude": 0.0,
    "longitude": 0.0,
    "url": "https://example.com/..."
  },
  "total_results": 0,
  "count": 0,
  "results": [
    {
      "rank": 0,
      "location_id": "1234567890",
      "geo_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "review_count": 0,
      "categories": [
        "string"
      ],
      "neighborhood": "string",
      "open_status": "string",
      "price_from": 0.0,
      "price_currency": "string",
      "price_text": "string",
      "description": "string",
      "review_snippet": "string",
      "image": "string",
      "award": "string",
      "latitude": 0.0,
      "longitude": 0.0
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TripAdvisor Attraction Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tripadvisor/attractions/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Singapore"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
