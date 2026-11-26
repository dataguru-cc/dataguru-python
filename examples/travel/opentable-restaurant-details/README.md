# OpenTable Restaurant Details API: Python example

Get an OpenTable restaurant from its URL, including cuisine, price band, detailed diner ratings, review summary, recent reviews, address and coordinates, contact details, hours, dress code, amenities, menus, experiences, popular dishes, photos, private dining and FAQs.

A working Python example for the DataGuru **OpenTable Restaurant Details API**, a OpenTable scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/opentable-restaurant-details/
- Documentation: https://dataguru.cc/documentation/opentable-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/opentable/restaurants/details`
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
| `restaurant_url` | string | yes | Full OpenTable restaurant URL (e.g. https://www.opentable.com/r/the-original-ivy-west-end-london). |

## Response

Top-level fields: `restaurant_id`, `name`, `url`, `permanently_closed`, `cuisine`, `cuisines`, `dining_style`, `price_band`, `price_level`, `currency_symbol`, `description`, `review_summary`, `rating`, `ratings`, `rating_distribution`, `rated_review_count`, `review_count`, `recent_bookings`, `review_tags`, `awards`, `address`, `neighborhood`, `metro`, `cross_street`, `latitude`, `longitude`, `time_zone`, `phone`, `website`, `facebook_url`, `hours`, `dress_code`, `parking`, `parking_details`, `public_transit`, `executive_chef`, `entertainment`, `catering`, `amenities`, `payment_options`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "restaurant_id": 0,
  "name": "string",
  "url": "https://example.com/...",
  "permanently_closed": false,
  "cuisine": "string",
  "cuisines": [
    "string"
  ],
  "dining_style": "string",
  "price_band": "string",
  "price_level": 0,
  "currency_symbol": "string",
  "description": "string",
  "review_summary": "string",
  "rating": 0.0,
  "ratings": {
    "overall": 0.0,
    "food": 0.0,
    "service": 0.0,
    "ambience": 0.0,
    "value": 0.0,
    "noise": 0.0
  },
  "rating_distribution": {},
  "rated_review_count": 0,
  "review_count": 0,
  "recent_bookings": 0,
  "review_tags": [
    "string"
  ],
  "awards": [
    "string"
  ],
  "address": {
    "full": "string",
    "line1": "string",
    "line2": "string",
    "city": "string",
    "state": "string",
    "postal_code": "string",
    "country": "string"
  },
  "neighborhood": "string",
  "metro": "string",
  "cross_street": "string",
  "latitude": 0.0,
  "longitude": 0.0,
  "time_zone": "string",
  "phone": "string",
  "website": "string",
  "facebook_url": "https://example.com/...",
  "hours": [
    "string"
  ],
  "dress_code": "string",
  "parking": "string",
  "parking_details": "string",
  "public_transit": "string",
  "executive_chef": "string",
  "entertainment": "string",
  "catering": "string",
  "amenities": [
    "string"
  ],
  "payment_options": [
    "string"
  ],
  "outdoor_seating": false,
  "bar_seating": false,
  "max_party_size": 0,
  "booking_window_days": 0,
  "takeout": false,
  "order_online_url": "https://example.com/...",
  "delivery_partners": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "private_dining": {
    "available": false,
    "description": "string",
    "phone": "string",
    "largest_capacity": 0,
    "rooms": [
      {
        "name": "string",
        "description": "string",
        "max_capacity": 0
      }
    ]
  },
  "profile_photo": "string",
  "photos": [
    {
      "url": "https://example.com/...",
      "category": "string",
      "source": "string",
      "width": 0,
      "height": 0
    }
  ],
  "photo_count": 0,
  "popular_dishes": [
    {
      "name": "string",
      "description": "string",
      "review_count": 0,
      "photo": "string"
    }
  ],
  "experiences": [
    {
      "experience_id": 0,
      "name": "string",
      "type": "string",
      "description": "string",
      "price_from": 0.0,
      "currency": "USD",
      "price_type": "string",
      "start_date": "2026-01-01T12:00:00Z",
      "end_date": "2026-01-01T12:00:00Z",
      "bookable": false,
      "sold_out": false
    }
  ],
  "menus": [
    {
      "title": "string",
      "currency": "USD",
      "sections": [
        {
          "title": "string",
          "description": "string",
          "items": [
            {
              "name": "string",
              "description": "string",
              "price": 0.0
            }
          ]
        }
      ]
    }
  ],
  "reviews": [
    {
      "review_id": "1234567890",
      "text": "string",
      "rating": 0.0,
      "food": 0.0,
      "service": 0.0,
      "ambience": 0.0,
      "value": 0.0,
      "noise": "string",
      "author": "string",
      "author_metro": "string",
      "author_review_count": 0,
      "submitted_at": "2026-01-01T12:00:00Z",
      "dined_at": "2026-01-01T12:00:00Z",
      "helpful_votes": 0,
      "restaurant_reply": "string",
      "photos": [
        "string"
      ]
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "featured_in": [
    {
      "title": "string",
      "url": "https://example.com/...",
      "summary": "string"
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenTable Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opentable/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.opentable.com/r/the-original-ivy-west-end-london"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
