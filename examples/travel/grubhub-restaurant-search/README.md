# Grubhub Restaurant Search API: Python example

Find Grubhub restaurants delivering to (or offering pickup near) a US address or coordinates, optionally for a cuisine, dish or name, with ratings, price level, cuisines, address, coordinates, distance, delivery time, fees and order minimum.

A working Python example for the DataGuru **Grubhub Restaurant Search API**, a Grubhub scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/grubhub-restaurant-search/
- Documentation: https://dataguru.cc/documentation/grubhub-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/grubhub/restaurants/search`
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
| `address` | string | no | US street address, ZIP code or "City, ST" to search around, e.g. "New York, NY" or "60601". Not needed when latitude and longitude are given. |
| `latitude` | number | no | Latitude of the search point, e.g. 40.7128. Use together with longitude instead of an address. |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `20`. |
| `longitude` | number | no | Longitude of the search point, e.g. -74.006. Use together with latitude instead of an address. |
| `order_method` | string | no | "delivery" for restaurants that deliver to the location, "pickup" for restaurants nearby offering pickup. Default: `delivery`. |
| `query` | string | no | Optional cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "tacos". Leave empty to list nearby restaurants. |

## Response

Top-level fields: `location`, `latitude`, `longitude`, `query`, `order_method`, `total_results`, `count`, `restaurants`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location": "string",
  "latitude": 0.0,
  "longitude": 0.0,
  "query": "string",
  "order_method": "delivery",
  "total_results": 0,
  "count": 0,
  "restaurants": [
    {
      "position": 0,
      "restaurant_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "rating": 0.0,
      "rating_count": 0,
      "price_level": 0,
      "cuisines": [
        "string"
      ],
      "description": "string",
      "address": {
        "street": "string",
        "city": "string",
        "state": "string",
        "postal_code": "string"
      },
      "latitude": 0.0,
      "longitude": 0.0,
      "phone": "string",
      "distance_miles": 0.0,
      "delivery_time_minutes": {
        "min": 0,
        "max": 0
      },
      "pickup_time_minutes": 0,
      "delivery_fee": 0.0,
      "delivery_minimum": 0.0,
      "offers_delivery": false,
      "offers_pickup": false,
      "open_now": false,
      "next_open_at": "2026-01-01T12:00:00Z",
      "next_closed_at": "2026-01-01T12:00:00Z",
      "grubhub_plus": false,
      "coupons_available": false,
      "rating_facets": [
        {
          "name": "string",
          "positive_percent": 0.0,
          "responses": 0
        }
      ],
      "logo": "string",
      "image": "string",
      "time_zone": "string"
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Grubhub Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/grubhub/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizza", "address": "New York, NY"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
