# Vrbo Pricing & Availability API: Python example

Get live rental rate quotes, cleaning fees, service fees, and date availability from Vrbo.

A working Python example for the DataGuru **Vrbo Pricing & Availability API**, a Vrbo scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/vrbo-pricing-availability/
- Documentation: https://dataguru.cc/documentation/vrbo-pricing-availability/
- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/pricing-availability`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Vrbo Vacation Rentals Search](../../travel/vrbo-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `target` | string | yes | Destination or property ID |

## Response

Top-level fields: `area`, `url`, `check_in`, `check_out`, `adults`, `available_booking_dates`, `total_available_properties`, `properties`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "area": "string",
  "url": "https://example.com/...",
  "check_in": "string",
  "check_out": "string",
  "adults": 0,
  "available_booking_dates": [
    "string"
  ],
  "total_available_properties": 0,
  "properties": [
    {
      "property_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "property_type": "string",
      "space_info": "string",
      "rating": 0.0,
      "rating_label": "string",
      "reviews_count": 0,
      "pricing": {
        "nightly_rate": 0.0,
        "nightly_rate_display": "string",
        "cleaning_fee": 0.0,
        "service_fee": 0.0,
        "total_price_for_dates": 0.0,
        "total_price_display": "string",
        "currency": "USD",
        "fees_info": "string"
      },
      "availability": {
        "is_available_for_dates": false,
        "check_in": "string",
        "check_out": "string",
        "available_booking_dates": [
          "string"
        ]
      },
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      },
      "badges": [
        "string"
      ],
      "thumbnail_url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Vrbo Pricing & Availability",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/vrbo/pricing-availability" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
