# Airbnb Hotels Search API: Python example

Search boutique and hotel listings on Airbnb with ratings, pricing, and availability.

A working Python example for the DataGuru **Airbnb Hotels Search API**, a Airbnb scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/airbnb-hotels/
- Documentation: https://dataguru.cc/documentation/airbnb-hotels/
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/hotels`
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
| `adults` | integer | no | Number of adult guests Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City or region, e.g. Paris, France |
| `page` | integer | no | Page number Default: `1`. |

## Response

Top-level fields: `query`, `url`, `page`, `adults`, `date_range`, `total_hotels_available`, `hotels`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "url": "https://example.com/...",
  "page": 0,
  "adults": 0,
  "date_range": {
    "check_in": "string",
    "check_out": "string"
  },
  "total_hotels_available": 0,
  "hotels": [
    {
      "hotel_id": "1234567890",
      "room_listing_id": "1234567890",
      "url": "https://example.com/...",
      "hotel_name": "string",
      "location": "string",
      "room_name": "string",
      "room_type_disclaimer": "string",
      "rating": 0.0,
      "reviews_count": 0,
      "available_for_stay": false,
      "pricing": {
        "display_total": "string",
        "discounted_price": "string",
        "original_price": "string",
        "qualifier": "string",
        "price_breakdown": [
          {
            "description": "string",
            "price": "string"
          }
        ]
      },
      "latitude": 0.0,
      "longitude": 0.0,
      "badges": [
        "string"
      ],
      "promotions": [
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
    "endpoint": "Airbnb Hotels Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/hotels" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Paris, France"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
