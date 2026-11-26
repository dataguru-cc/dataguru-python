# DoorDash Restaurant Search API: Python example

Find top DoorDash restaurants delivering in a US city, optionally for a cuisine, dish or name, with ratings, review counts, price level, categories, address, coordinates, delivery time and fee, popular dishes with prices and recent reviews.

A working Python example for the DataGuru **DoorDash Restaurant Search API**, a DoorDash scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/doordash-restaurant-search/
- Documentation: https://dataguru.cc/documentation/doordash-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/doordash/restaurants/search`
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
| `city` | string | yes | US city and two-letter state code, e.g. "San Francisco, CA" or "Austin, TX". |
| `limit` | integer | no | Maximum number of restaurants to return (1-50). Default: `50`. |
| `query` | string | no | Optional cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "tacos". Leave empty to list the city's top restaurants. |

## Response

Top-level fields: `city`, `query`, `match_type`, `title`, `count`, `search_url`, `restaurants`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "city": "string",
  "query": "string",
  "match_type": "city",
  "title": "string",
  "count": 0,
  "search_url": "https://example.com/...",
  "restaurants": [
    {
      "position": 0,
      "store_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "review_count": 0,
      "review_count_display": "string",
      "price_level": 0,
      "categories": [
        "string"
      ],
      "city": "string",
      "address": {
        "full": "string",
        "street": "string",
        "city": "string",
        "state": "string",
        "postal_code": "string",
        "country": "string"
      },
      "latitude": 0.0,
      "longitude": 0.0,
      "eta_minutes": 0,
      "distance": "string",
      "delivery_fee": "string",
      "dashpass_eligible": false,
      "offers_pickup": false,
      "sponsored": false,
      "logo": "string",
      "popular_items": [
        {
          "item_id": "1234567890",
          "name": "string",
          "description": "string",
          "price": 0.0,
          "image": "string"
        }
      ],
      "reviews": [
        {
          "author": "string",
          "rating": 0,
          "date": "2026-01-01T12:00:00Z",
          "text": "string"
        }
      ]
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "DoorDash Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/doordash/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "San Francisco, CA"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
