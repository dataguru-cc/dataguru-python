# OpenTable Restaurant Search API: Python example

Search OpenTable restaurants by cuisine, name or keyword in a city and get matching restaurants with cuisine, price band, diner ratings, review counts, neighborhood, address, coordinates, phone, photos and takeout options.

A working Python example for the DataGuru **OpenTable Restaurant Search API**, a OpenTable scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/opentable-restaurant-search/
- Documentation: https://dataguru.cc/documentation/opentable-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/opentable/restaurants/search`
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
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `50`. |
| `query` | string | yes | What to search for, including the city, e.g. "italian new york", "steakhouse chicago" or "London". |

## Response

Top-level fields: `query`, `keywords`, `metro_id`, `search_latitude`, `search_longitude`, `total_results`, `count`, `search_url`, `restaurants`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "keywords": "string",
  "metro_id": 0,
  "search_latitude": 0.0,
  "search_longitude": 0.0,
  "total_results": 0,
  "count": 0,
  "search_url": "https://example.com/...",
  "restaurants": [
    {
      "position": 0,
      "restaurant_id": 0,
      "name": "string",
      "url": "https://example.com/...",
      "cuisine": "string",
      "dining_style": "string",
      "price_band": "string",
      "price_level": 0,
      "currency_symbol": "string",
      "rating": 0.0,
      "review_count": 0,
      "recent_bookings": 0,
      "neighborhood": "string",
      "address": {
        "full": "string",
        "line1": "string",
        "line2": "string",
        "city": "string",
        "state": "string",
        "postal_code": "string",
        "country": "string"
      },
      "latitude": 0.0,
      "longitude": 0.0,
      "phone": "string",
      "description": "string",
      "review_highlight": "string",
      "photos": [
        "string"
      ],
      "outdoor_seating": false,
      "bar_seating": false,
      "max_party_size": 0,
      "private_dining": false,
      "takeout": false,
      "order_online_url": "https://example.com/...",
      "delivery_partners": [
        {
          "name": "string",
          "url": "https://example.com/..."
        }
      ],
      "awards": [
        "string"
      ],
      "offers": [
        "string"
      ],
      "just_added": false
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenTable Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opentable/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "italian new york"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
