# Hotels.com Property Details API: Python example

Extract full hotel details, street address, coordinates, descriptions, languages, categorized amenities, highlights, nearby places, policies, room offers, and gallery photos from Hotels.com.

A working Python example for the DataGuru **Hotels.com Property Details API**, a Hotels.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/hotels-com-details/
- Documentation: https://dataguru.cc/documentation/hotels-com-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/details`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Hotels.com Search](../../travel/hotels-com-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD); defaults to 14 days ahead if omitted |
| `check_out` | string | no | Check-out date (YYYY-MM-DD); defaults to 16 days ahead if omitted |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |
| `target` | string | yes | Full Hotels.com hotel URL, ho-prefixed slug, or numeric hotel ID |

## Response

Top-level fields: `hotel_id`, `name`, `url`, `check_in`, `check_out`, `star_rating`, `vip_access`, `address`, `coordinates`, `rating`, `rating_label`, `reviews_count`, `tagline`, `description`, `area_description`, `languages`, `top_amenities`, `amenities_by_category`, `all_amenities`, `highlights`, `nearby_places`, `policies`, `rooms`, `photos`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "hotel_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "check_in": "string",
  "check_out": "string",
  "star_rating": 0.0,
  "vip_access": false,
  "address": "string",
  "coordinates": {
    "latitude": 0.0,
    "longitude": 0.0
  },
  "rating": 0.0,
  "rating_label": "string",
  "reviews_count": 0,
  "tagline": "string",
  "description": "string",
  "area_description": "string",
  "languages": [
    "string"
  ],
  "top_amenities": [
    "string"
  ],
  "amenities_by_category": {},
  "all_amenities": [
    "string"
  ],
  "highlights": [
    {
      "title": "string",
      "description": "string"
    }
  ],
  "nearby_places": [
    {
      "name": "string",
      "category": "string",
      "distance": "string"
    }
  ],
  "policies": {},
  "rooms": [
    {
      "name": "string",
      "rating": 0.0,
      "nightly_price": "string",
      "total_price": "string",
      "cancellation_policy": "string",
      "specs": [
        "string"
      ]
    }
  ],
  "photos": [
    "https://example.com/..."
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Hotels.com Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/hotels-com/details" \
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
