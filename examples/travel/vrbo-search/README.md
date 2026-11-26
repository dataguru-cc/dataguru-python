# Vrbo Vacation Rentals Search API: Python example

Search vacation rentals, beach houses, and cabins on Vrbo with pricing and photos.

A working Python example for the DataGuru **Vrbo Vacation Rentals Search API**, a Vrbo scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/vrbo-search/
- Documentation: https://dataguru.cc/documentation/vrbo-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/search`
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
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City, destination, or region, e.g. Miami Beach |

## Response

Top-level fields: `destination`, `url`, `check_in`, `check_out`, `adults`, `total_results`, `properties`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "destination": "string",
  "url": "https://example.com/...",
  "check_in": "string",
  "check_out": "string",
  "adults": 0,
  "total_results": 0,
  "properties": [
    {
      "property_id": "1234567890",
      "url": "https://example.com/...",
      "title": "string",
      "property_type": "string",
      "rating": 0.0,
      "rating_label": "string",
      "reviews_count": 0,
      "pricing": {
        "nightly_rate": "string",
        "total_price": "string",
        "qualifier": "string",
        "fees_info": "string"
      },
      "space_info": "string",
      "badges": [
        "string"
      ],
      "thumbnail_url": "https://example.com/...",
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Vrbo Vacation Rentals Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/vrbo/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Miami"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
