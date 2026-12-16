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
  "query": "pizza",
  "address": "1 Market St, San Francisco, CA",
  "resolved_address": "1 Market St, San Francisco, CA 94105, USA",
  "latitude": 37.7937454,
  "longitude": -122.3951532,
  "count": 50,
  "has_more": true,
  "restaurants": [
    {
      "store_id": "4842e6fb-3666-4b5c-9551-ea2f78c4c497",
      "name": "Cali's Sports Bar & Kitchen",
      "url": "https://www.ubereats.com/store/calis-sports-bar-%26-kitchen/SELm-zZmS1yVUeoveMTElw",
      "rating": 4.46,
      "review_count": 22,
      "review_count_display": "22",
      "eta_min_minutes": 43,
      "eta_max_minutes": 73,
      "eta_text": "Delivered in 43 to 73 min",
      "is_open": true,
      "badges": [
        "Great value"
      ],
      "latitude": 37.8675,
      "longitude": -122.2588,
      "image": "https://tb-static.uber.com/prod/image-proc/processed_images/bd03e29be517a5eca7683e43dc8becf9/cc592037c936600295e9961933037e19.jpeg",
      "matching_items": [],
      "position": 12
    },
    {
      "store_id": "ff362c73-28e8-5ed7-aa67-fd01465db90d",
      "name": "Safeway",
      "url": "https://www.ubereats.com/store/safeway-15-marina-blvd/_zYscyjoXteqZ_0BRl25DQ",
      "rating": 4.8,
      "review_count": 6000,
      "review_count_display": "6,000+",
      "eta_min_minutes": 49,
      "eta_max_minutes": 88,
      "eta_text": "6:01AM",
      "is_open": true,
      "badges": [
        "Benefits eligible",
        "SNAP"
      ],
      "latitude": 37.8047,
      "longitude": -122.433,
      "image": "https://tb-static.uber.com/prod/image-proc/processed_images/e35beae6427b90620baf0d39b20ba80c/8dc943a74b6bb40c68ebe46123465da2.jpeg",
      "matching_items": [],
      "position": 18
    },
    {
      "store_id": "df016065-47db-5fae-80d0-d5ac4989da71",
      "name": "The Posh Bagel",
      "url": "https://www.ubereats.com/store/the-posh-bagel/3wFgZUfbX66A0NWsSYnacQ",
      "rating": 4.75,
      "review_count": 4,
      "review_count_display": "4",
      "eta_min_minutes": 43,
      "eta_max_minutes": 72,
      "eta_text": "",
      "is_open": true,
      "badges": [
        "14.4 mi",
        "New",
        "Great value"
      ],
      "latitude": 37.5861,
      "longitude": -122.3652,
      "image": "https://tb-static.uber.com/prod/image-proc/processed_images/357d3e7ada16c5d1971b186a644fca9f/3d6a90d5a1201fa9b18624b830505f40.jpeg",
      "matching_items": [],
      "position": 22
    }
  ],
  "time_taken": 2.64,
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
