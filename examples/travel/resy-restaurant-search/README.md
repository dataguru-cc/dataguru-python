# Resy Restaurant Search API: Python example

Search Resy restaurants in a city, optionally by cuisine, name or keyword, and get matching restaurants with cuisine, price band, ratings, neighborhood, coordinates, phone, photos and the open reservation times for a date and party size.

A working Python example for the DataGuru **Resy Restaurant Search API**, a Resy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/resy-restaurant-search/
- Documentation: https://dataguru.cc/documentation/resy-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/resy/restaurants/search`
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
| `city` | string | no | Resy city as a code ("ny", "la", "chi"), city slug ("new-york-ny") or name ("Miami"). Default ny. |
| `date` | string | no | Date to check open reservation times for, YYYY-MM-DD (default today in the city). |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `20`. |
| `party_size` | integer | no | Number of guests for the reservation times (1-20, default 2). |
| `query` | string | no | Optional cuisine, restaurant name or keyword, e.g. "italian" or "sushi". Leave empty to list restaurants in the city. |

## Response

Top-level fields: `query`, `city`, `date`, `party_size`, `total_results`, `results_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "city": {
    "name": "string",
    "code": "string",
    "url_slug": "https://example.com/...",
    "country_code": "string",
    "time_zone": "string"
  },
  "date": "2026-01-01T12:00:00Z",
  "party_size": 0,
  "total_results": 0,
  "results_count": 0,
  "results": [
    {
      "id": 0,
      "name": "string",
      "url": "https://example.com/...",
      "url_slug": "https://example.com/...",
      "cuisine": [
        "string"
      ],
      "price_range": "string",
      "price_range_level": 0,
      "rating": 0.0,
      "rating_count": 0,
      "neighborhood": "string",
      "locality": "string",
      "region": "string",
      "country": "string",
      "city": "string",
      "city_code": "string",
      "latitude": 0.0,
      "longitude": 0.0,
      "distance_miles": 0.0,
      "phone": "string",
      "currency": "USD",
      "max_party_size": 0,
      "description": "string",
      "collections": [
        "string"
      ],
      "images": [
        "string"
      ],
      "available_times": [
        {
          "time": "string",
          "start": "string",
          "end": "string",
          "seating_type": "string"
        }
      ],
      "available_times_count": 0
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Resy Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/resy/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizza", "city": "new-york-ny"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
