# Resy Restaurant Details API: Python example

Get a Resy restaurant from its URL, including cuisine, price band, rating, descriptions and booking notes, address and coordinates, phone, website, social links, party sizes, guides it features in, photos and the open reservation times for a date and party size.

A working Python example for the DataGuru **Resy Restaurant Details API**, a Resy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/resy-restaurant-details/
- Documentation: https://dataguru.cc/documentation/resy-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/resy/restaurants/details`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `date` | string | no | Date to check open reservation times for, YYYY-MM-DD (default today at the restaurant). |
| `party_size` | integer | no | Number of guests for the reservation times (1-20, default 2). |
| `restaurant_url` | string | yes | Full Resy restaurant URL (e.g. https://resy.com/cities/new-york-ny/venues/crazy-pizza). |

## Response

Top-level fields: `id`, `name`, `url`, `url_slug`, `cuisine`, `price_range`, `price_range_level`, `rating`, `rating_count`, `rating_scale`, `description`, `why_we_like_it`, `tagline`, `need_to_know`, `from_the_venue`, `large_party_message`, `address`, `neighborhood`, `city`, `latitude`, `longitude`, `time_zone`, `currency`, `phone`, `website`, `menu_url`, `social`, `min_party_size`, `max_party_size`, `restaurant_group`, `collections`, `awards`, `links`, `images`, `reopen_date`, `is_active`, `availability`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": 85342,
  "name": "Crazy Pizza",
  "url": "https://resy.com/cities/new-york-ny/venues/crazy-pizza",
  "url_slug": "crazy-pizza",
  "cuisine": "Italian & Pizza",
  "price_range": "$$",
  "price_range_level": 2,
  "rating": 4.22,
  "rating_count": 602,
  "rating_scale": 5,
  "description": "Crazy Pizza brings its electrifying energy to SoHo, one of New York's most iconic neighborhoods. Here, Italian style meets entertainment, and pizza, thin, crispy, and spectacular, takes center stage in a truly unique experience.\n\nOpen every day, it's a go-to spot for a lively lunch, a gathering with friends, or a celebration worth remembering.\n\nEvery detail is designed to surprise: dynamic…",
  "why_we_like_it": "Head here for dinner and a show … or a show with dinner? At Crazy Pizza, pizzaiolos spin enormous rounds of pie dough above their heads right in front of you. The spot boasts tons of locations across the world, but this marks the very first stateside outpost.",
  "tagline": null,
  "need_to_know": "Friday and Saturday reservations from 7:00 PM onward are limited to guests 21+ and up.",
  "from_the_venue": null,
  "large_party_message": "For parties of 9 and larger, we offer a limited number of large party tables each evening with a $100 prix-fixe menu. Reservations for large groups can be booked by emailing name@example.com.",
  "address": {
    "full": "218 Lafayette St., New York, NY 10012, United States",
    "street": "218 Lafayette St.",
    "street_2": null,
    "city": "New York",
    "region": "NY",
    "postal_code": "10012",
    "country": "United States",
    "country_code": "US",
    "cross_streets": [
      "Spring Street",
      "Kenmare Street"
    ]
  },
  "neighborhood": "SoHo",
  "city": {
    "code": "ny",
    "url_slug": "new-york-ny"
  },
  "latitude": 40.722183,
  "longitude": -73.997787,
  "time_zone": "EST5EDT",
  "currency": "USD",
  "phone": "+1 555-0100",
  "website": "https://crazypizza.com/new-york-city/",
  "menu_url": null,
  "social": [
    {
      "network": "instagram",
      "handle": "crazypizz.nyc"
    }
  ],
  "min_party_size": 1,
  "max_party_size": 8,
  "restaurant_group": "Crazy Pizza",
  "collections": [
    {
      "name": "New York’s Best Pizza Spots",
      "description": "From wood-fired Neapolitan pies to old-school slice shops, here are some excellent places to eat pizza in the greater New York area."
    },
    {
      "name": "Events",
      "description": "A link to the events discovery page."
    }
  ],
  "awards": [],
  "links": [
    {
      "label": "Gift Cards",
      "url": "https://crazypizza.securetree.com/"
    }
  ],
  "images": [
    "https://image.resy.com/3/003/2/85342/fad28cd7ad549bd07cf185f76827979920febf96/jpg",
    "https://image.resy.com/3/003/2/85342/b89ff11d820284d3a718650a2ab3a35ec3669ec1/jpg",
    "https://image.resy.com/3/003/2/85342/0d39f1a493a9a6aaf47aecb35ece36ece7172835/jpg",
    "https://image.resy.com/3/003/2/85342/17390c821bc0d603cfd5ba5e49608e0c57a7e484/jpg",
    "https://image.resy.com/3/003/2/85342/1d4b6f1c458438eff39782c3f1565f1cc0fb0893/jpg"
  ],
  "reopen_date": null,
  "is_active": true,
  "availability": {
    "date": "2026-12-15",
    "party_size": 2,
    "times": [
      {
        "time": "12:00",
        "start": "2026-12-15 12:00:00",
        "end": "2026-12-15 13:30:00",
        "seating_type": "Bar"
      },
      {
        "time": "12:00",
        "start": "2026-12-15 12:00:00",
        "end": "2026-12-15 13:30:00",
        "seating_type": "Dining Room"
      }
    ],
    "times_count": 56,
    "status": "available"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Resy Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/resy/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://resy.com/cities/new-york-ny/venues/crazy-pizza"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
