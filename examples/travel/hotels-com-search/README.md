# Hotels.com Search API: Python example

Search hotels and stays on Hotels.com with nightly prices, total stay rates, ratings, and popular filters.

A working Python example for the DataGuru **Hotels.com Search API**, a Hotels.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/hotels-com-search/
- Documentation: https://dataguru.cc/documentation/hotels-com-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/search`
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
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City, destination, or Hotels.com search URL, e.g. Dubai |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |

## Response

Top-level fields: `destination`, `url`, `heading`, `check_in`, `check_out`, `adults`, `total_results`, `hotels`, `popular_filters`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "destination": "string",
  "url": "https://example.com/...",
  "heading": "string",
  "check_in": "string",
  "check_out": "string",
  "adults": 0,
  "total_results": 0,
  "hotels": [
    {
      "hotel_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "neighborhood": "string",
      "highlights": [
        "string"
      ],
      "rating": 0.0,
      "rating_label": "string",
      "reviews_count": 0,
      "pricing": {
        "nightly_rate": "string",
        "total_price": "string",
        "previous_price": "string",
        "discount": "string"
      },
      "is_sponsored": false,
      "thumbnail_url": "https://example.com/...",
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      }
    }
  ],
  "popular_filters": [
    "string"
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Hotels.com Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/hotels-com/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Dubai"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
