# Airbnb Property Details API: Python example

Get detailed listing info for an Airbnb home including title, price, bedrooms, rating, host, and amenities.

A working Python example for the DataGuru **Airbnb Property Details API**, a Airbnb scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/airbnb-details/
- Documentation: https://dataguru.cc/documentation/airbnb-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/details`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Airbnb Search](../../travel/airbnb-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Airbnb listing URL or listing ID |

## Response

Top-level fields: `property_id`, `url`, `title`, `description`, `property_type`, `rating_metrics`, `guests_mention`, `first_page_reviews`, `property_attributes`, `location`, `host_or_hotel_management`, `photos`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "property_id": "1234567890",
  "url": "https://example.com/...",
  "title": "string",
  "description": "string",
  "property_type": "string",
  "rating_metrics": {
    "overall_rating": 0.0,
    "total_reviews": 0,
    "cleanliness_rating": 0.0,
    "accuracy_rating": 0.0,
    "check_in_rating": 0.0,
    "communication_rating": 0.0,
    "location_rating": 0.0,
    "value_rating": 0.0
  },
  "guests_mention": [
    {
      "mention": "string",
      "count": 0
    }
  ],
  "first_page_reviews": [
    {
      "reviewer": "string",
      "location": "string",
      "rating": "string",
      "stay_info": "string",
      "room_stayed": "string",
      "comment": "string"
    }
  ],
  "property_attributes": {
    "max_guest_capacity": 0,
    "bedroom_count": 0,
    "bed_count": 0,
    "bathroom_count": 0.0,
    "sleeping_arrangements": [
      {
        "room": "string",
        "beds": "string"
      }
    ],
    "amenity_checklist": {
      "wifi": false,
      "pool": false,
      "kitchen": false,
      "hot_tub": false,
      "ev_charger": false,
      "air_conditioning": false,
      "free_parking": false,
      "dedicated_workspace": false
    },
    "all_amenities": [
      "string"
    ],
    "house_rules": [
      "string"
    ]
  },
  "location": {
    "display_location": "string"
  },
  "host_or_hotel_management": {
    "name": "string",
    "superhost": false,
    "verified": false,
    "response_rate_pct": 0,
    "response_time": "string",
    "years_hosting": 0,
    "total_reviews": 0,
    "rating": 0.0,
    "profile_picture": "https://example.com/..."
  },
  "photos": [
    "https://example.com/..."
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/details" \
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
