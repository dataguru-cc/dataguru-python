# Vrbo Property Details API: Python example

Extract Vrbo rental property details, amenities, host badge, house rules, and room configurations.

A working Python example for the DataGuru **Vrbo Property Details API**, a Vrbo scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/vrbo-details/
- Documentation: https://dataguru.cc/documentation/vrbo-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/vrbo/details`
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
| `target` | string | yes | Vrbo property URL or property ID |

## Response

Top-level fields: `property_id`, `url`, `listing_metadata`, `property_attributes`, `rating_metrics`, `location`, `photos`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "property_id": "1234567890",
  "url": "https://example.com/...",
  "listing_metadata": {
    "listing_id": "1234567890",
    "title": "string",
    "room_type": "string",
    "host_name": "string",
    "superhost_status": false,
    "host_response_rate_pct": 0.0,
    "cancellation_policy_type": "string",
    "languages_spoken": [
      "string"
    ],
    "host_profile_image": "string"
  },
  "property_attributes": {
    "max_guest_capacity": 0,
    "bedroom_count": 0,
    "bed_count": 0,
    "bathroom_count": 0.0,
    "sleeping_arrangements": "string",
    "amenity_checklist": {
      "wifi": false,
      "pool": false,
      "kitchen": false,
      "hot_tub": false,
      "ev_charger": false,
      "ac": false,
      "parking": false,
      "pet_friendly": false
    },
    "all_amenities": [
      "string"
    ],
    "house_rules": [
      "string"
    ]
  },
  "rating_metrics": {
    "overall_rating": 0.0,
    "max_rating": 10.0,
    "rating_label": "string",
    "total_reviews": 0
  },
  "location": {
    "display_location": "string",
    "neighborhood_overview": "string",
    "latitude": 0.0,
    "longitude": 0.0,
    "nearby_places": [
      {
        "name": "string",
        "distance": "string",
        "more_info": "string"
      }
    ]
  },
  "photos": [
    "https://example.com/..."
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Vrbo Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/vrbo/details" \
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
