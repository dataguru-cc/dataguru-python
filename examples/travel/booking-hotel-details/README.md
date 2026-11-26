# Booking.com Hotel Details API: Python example

Get a Booking.com property from its URL, including description, address, star rating, review scores and featured reviews, facilities, house rules, photos, room types and, for given dates, the available offers with prices.

A working Python example for the DataGuru **Booking.com Hotel Details API**, a Booking.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/booking-hotel-details/
- Documentation: https://dataguru.cc/documentation/booking-hotel-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Optional check-in date (YYYY-MM-DD) to get room offers and prices. |
| `checkout` | string | no | Optional checkout date (YYYY-MM-DD). Defaults to one night after check-in. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `hotel_url` | string | yes | Full Booking.com hotel URL (e.g. https://www.booking.com/hotel/sg/marina-bay-sands.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `rooms` | integer | no | Number of rooms (default 1). |

## Response

Top-level fields: `hotel_id`, `name`, `url`, `property_type`, `star_rating`, `brands`, `description`, `address`, `latitude`, `longitude`, `reviews`, `popular_facilities`, `highlights`, `photos`, `house_rules`, `fine_print`, `languages_spoken`, `meals`, `hotel_currency`, `rooms`, `stay`, `offers`, `lowest_price`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "hotel_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "property_type": "string",
  "star_rating": 0.0,
  "brands": [
    "string"
  ],
  "description": "string",
  "address": {
    "full": "string",
    "short": "string",
    "city": "string",
    "postal_code": "string",
    "country": "string",
    "country_code": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "reviews": {
    "score": 0.0,
    "score_word": "string",
    "count": 0,
    "subscores": [
      {
        "name": "string",
        "key": "string",
        "score": 0.0,
        "count": 0
      }
    ],
    "featured_reviews": [
      {
        "review_id": "1234567890",
        "guest_name": "string",
        "guest_country": "string",
        "score": 0.0,
        "title": "string",
        "positive": "string",
        "negative": "string",
        "date": "2026-01-01T12:00:00Z",
        "traveller_type": "string",
        "room_type": "string"
      }
    ]
  },
  "popular_facilities": [
    "string"
  ],
  "highlights": [
    {
      "name": "string",
      "details": [
        "string"
      ]
    }
  ],
  "photos": [
    "string"
  ],
  "house_rules": {
    "checkin_from": "string",
    "checkin_until": "string",
    "checkout_from": "string",
    "checkout_until": "string",
    "min_checkin_age": 0,
    "pets": "string",
    "children_allowed": false,
    "cribs_allowed": false,
    "extra_beds_allowed": false,
    "accepted_cards": [
      "string"
    ]
  },
  "fine_print": [
    "string"
  ],
  "languages_spoken": [
    "string"
  ],
  "meals": [
    {
      "type": "string",
      "price": "string",
      "style": [
        "string"
      ],
      "cuisine": [
        "string"
      ],
      "score": 0.0
    }
  ],
  "hotel_currency": "string",
  "rooms": [
    {
      "room_id": "1234567890",
      "name": "string",
      "description": "string",
      "size_m2": 0.0,
      "bed_options": [
        "string"
      ],
      "photos": [
        "string"
      ],
      "amenities": [
        "string"
      ]
    }
  ],
  "stay": {
    "checkin": "string",
    "checkout": "string",
    "nights": 0,
    "sold_out": false
  },
  "offers": [
    {
      "block_id": "1234567890",
      "room_id": "1234567890",
      "room_name": "string",
      "max_guests": 0,
      "price": {
        "total": 0.0,
        "total_formatted": "string",
        "currency": "USD",
        "original_total": 0.0,
        "original_total_formatted": "string",
        "per_night": 0.0
      },
      "conditions": [
        "string"
      ],
      "free_cancellation": false,
      "breakfast_included": false,
      "no_prepayment": false,
      "rooms_available": 0
    }
  ],
  "lowest_price": 0.0,
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Booking.com Hotel Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/booking/hotels/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hotel_url": "https://www.booking.com/hotel/sg/marina-bay-sands.html"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
