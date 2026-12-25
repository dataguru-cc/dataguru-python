# Airbnb Listing Reviews API: Python example

Extract guest reviews, ratings, comments, and reviewer profiles for an Airbnb listing.

A working Python example for the DataGuru **Airbnb Listing Reviews API**, a Airbnb scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/airbnb-reviews/
- Documentation: https://dataguru.cc/documentation/airbnb-reviews/
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/reviews`
- Price: $0.0025 per successful request ($2.50 per 1,000). New accounts get $1.00 of free credit.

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
  "listing_id": "49427482",
  "url": "https://www.airbnb.com/rooms/49427482",
  "property_name": "Super Mario's Sky Suite - Epic Universe 3 BD SUITE",
  "overall_rating": 4.96,
  "total_reviews": 205,
  "guest_reviews": {
    "cleanliness_rating": 5.0,
    "accuracy_rating": 5.0,
    "communication_rating": 4.9,
    "location_rating": 5.0,
    "check_in_rating": 5.0,
    "value_rating": 4.9,
    "rating_distribution": {
      "5": 0.9658536585365853,
      "4": 0.024390243902439025,
      "3": 0.00975609756097561,
      "2": 0,
      "1": 0
    },
    "guests_mention": [
      {
        "mention": "Family",
        "count": 76
      },
      {
        "mention": "Pool",
        "count": 26
      }
    ],
    "first_page_reviews": [
      {
        "reviewer": "Alex",
        "location": "Austin, Texas",
        "rating": "5 stars",
        "stay_info": "2 weeks ago · Stayed with kids",
        "room_stayed": "",
        "comment": "We had an absolutely amazing 5-day stay at this condo! Everything exceeded our expectations—the place was spotless, super comfortable, and had everything we needed… We had an absolutely amazing 5-day stay at this condo! Everything exceeded our expectations—the place was spotless, super comfortable, and had everything we needed to feel right at home. Great location, smooth check-in, and wonderful…"
      },
      {
        "reviewer": "Christi",
        "location": "3 years on Airbnb",
        "rating": "5 stars",
        "stay_info": "6 days ago · Stayed a few nights",
        "room_stayed": "",
        "comment": "This condo was so cute & exceptionally clean! It was 15-20 mins from all the Disney parks, had food places, Publix, coffee, whatever you need within walking distance. Victor was so nice… This condo was so cute & exceptionally clean! It was 15-20 mins from all the Disney parks, had food places, Publix, coffee, whatever you need within walking distance. Victor was so nice & responsive! My boys…"
      }
    ]
  },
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
