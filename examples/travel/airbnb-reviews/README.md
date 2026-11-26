# Airbnb Listing Reviews API: Python example

Extract guest reviews, ratings, comments, and reviewer profiles for an Airbnb listing.

A working Python example for the DataGuru **Airbnb Listing Reviews API**, a Airbnb scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/airbnb-reviews/
- Documentation: https://dataguru.cc/documentation/airbnb-reviews/
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/reviews`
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

Top-level fields: `listing_id`, `url`, `property_name`, `overall_rating`, `total_reviews`, `guest_reviews`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "listing_id": "1234567890",
  "url": "https://example.com/...",
  "property_name": "string",
  "overall_rating": 0.0,
  "total_reviews": 0,
  "guest_reviews": {
    "cleanliness_rating": 0.0,
    "accuracy_rating": 0.0,
    "communication_rating": 0.0,
    "location_rating": 0.0,
    "check_in_rating": 0.0,
    "value_rating": 0.0,
    "rating_distribution": {},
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
    ]
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Listing Reviews",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/reviews" \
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
