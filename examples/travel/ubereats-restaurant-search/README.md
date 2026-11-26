# Uber Eats Restaurant Search API: Python example

Search Uber Eats restaurants and shops for a cuisine, dish or name at a US address or city, with ratings, review counts, delivery time estimates, open status, badges, coordinates and images.

A working Python example for the DataGuru **Uber Eats Restaurant Search API**, a Uber Eats scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/ubereats-restaurant-search/
- Documentation: https://dataguru.cc/documentation/ubereats-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/ubereats/restaurants/search`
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
| `address` | string | yes | US delivery address or city, e.g. "1 Market St, San Francisco, CA" or "Austin, TX". Coordinates ("30.2672,-97.7431") and Uber Eats feed URLs also work. |
| `limit` | integer | no | Maximum number of restaurants to return (1-50). Default: `50`. |
| `query` | string | yes | Cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "Chipotle". |

## Response

Top-level fields: `query`, `address`, `resolved_address`, `latitude`, `longitude`, `count`, `has_more`, `time_taken`, `restaurants`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "address": "string",
  "resolved_address": "string",
  "latitude": 0.0,
  "longitude": 0.0,
  "count": 0,
  "has_more": false,
  "time_taken": 0.0,
  "restaurants": [
    {
      "position": 0,
      "store_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "review_count": 0,
      "review_count_display": "string",
      "eta_min_minutes": 0,
      "eta_max_minutes": 0,
      "eta_text": "string",
      "is_open": false,
      "badges": [
        "string"
      ],
      "latitude": 0.0,
      "longitude": 0.0,
      "image": "string",
      "matching_items": [
        {
          "name": "string",
          "price": 0.0,
          "image": "string"
        }
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Uber Eats Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ubereats/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address": "1 Market St, San Francisco, CA", "query": "pizza"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
