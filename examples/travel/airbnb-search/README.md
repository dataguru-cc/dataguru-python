# Airbnb Search API: Python example

Search homes and vacation rentals on Airbnb by location, dates, and guests.

A working Python example for the DataGuru **Airbnb Search API**, a Airbnb scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/airbnb-search/
- Documentation: https://dataguru.cc/documentation/airbnb-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/search`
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
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | City, state, or address to search, e.g. Orlando, FL |

## Response

Top-level fields: `query`, `url`, `page`, `check_in`, `check_out`, `total_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "url": "https://example.com/...",
  "page": 0,
  "check_in": "string",
  "check_out": "string",
  "total_results": 0,
  "results": [
    {
      "listing_id": "1234567890",
      "url": "https://example.com/...",
      "title": "string",
      "subtitle": "string",
      "rating": 0.0,
      "reviews_count": 0,
      "display_price": "string",
      "discounted_price": "string",
      "original_price": "string",
      "price_qualifier": "string",
      "latitude": 0.0,
      "longitude": 0.0,
      "badges": [
        "string"
      ],
      "photos": [
        "https://example.com/..."
      ]
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Orlando"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
