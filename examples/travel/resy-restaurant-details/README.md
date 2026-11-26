# Resy Restaurant Details API: Python example

Get a Resy restaurant from its URL, including cuisine, price band, rating, descriptions and booking notes, address and coordinates, phone, website, social links, party sizes, guides it features in, photos and the open reservation times for a date and party size.

A working Python example for the DataGuru **Resy Restaurant Details API**, a Resy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/resy-restaurant-details/
- Documentation: https://dataguru.cc/documentation/resy-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/resy/restaurants/details`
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
| `date` | string | no | Date to check open reservation times for, YYYY-MM-DD (default today at the restaurant). |
| `party_size` | integer | no | Number of guests for the reservation times (1-20, default 2). |
| `restaurant_url` | string | yes | Full Resy restaurant URL (e.g. https://resy.com/cities/new-york-ny/venues/crazy-pizza). |

## Response

Top-level fields: `id`, `name`, `url`, `url_slug`, `cuisine`, `price_range`, `price_range_level`, `rating`, `rating_count`, `rating_scale`, `description`, `why_we_like_it`, `tagline`, `need_to_know`, `from_the_venue`, `large_party_message`, `address`, `neighborhood`, `city`, `latitude`, `longitude`, `time_zone`, `currency`, `phone`, `website`, `menu_url`, `social`, `min_party_size`, `max_party_size`, `restaurant_group`, `collections`, `awards`, `links`, `images`, `reopen_date`, `is_active`, `availability`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": 0,
  "name": "string",
  "url": "https://example.com/...",
  "url_slug": "https://example.com/...",
  "cuisine": "string",
  "price_range": "string",
  "price_range_level": 0,
  "rating": 0.0,
  "rating_count": 0,
  "rating_scale": 0,
  "description": "string",
  "why_we_like_it": "string",
  "tagline": "string",
  "need_to_know": "string",
  "from_the_venue": "string",
  "large_party_message": "string",
  "address": {
    "full": "string",
    "street": "string",
    "street_2": "string",
    "city": "string",
    "region": "string",
    "postal_code": "string",
    "country": "string",
    "country_code": "string",
    "cross_streets": [
      "string"
    ]
  },
  "neighborhood": "string",
  "city": {
    "code": "string",
    "url_slug": "https://example.com/..."
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "time_zone": "string",
  "currency": "USD",
  "phone": "string",
  "website": "string",
  "menu_url": "https://example.com/...",
  "social": [
    {
      "network": "string",
      "handle": "string"
    }
  ],
  "min_party_size": 0,
  "max_party_size": 0,
  "restaurant_group": "string",
  "collections": [
    {
      "name": "string",
      "description": "string"
    }
  ],
  "awards": [
    "string"
  ],
  "links": [
    {
      "label": "string",
      "url": "https://example.com/..."
    }
  ],
  "images": [
    "string"
  ],
  "reopen_date": "2026-01-01T12:00:00Z",
  "is_active": false,
  "availability": {
    "date": "2026-01-01T12:00:00Z",
    "party_size": 0,
    "status": "available",
    "times_count": 0,
    "times": [
      {
        "time": "string",
        "start": "string",
        "end": "string",
        "seating_type": "string"
      }
    ]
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
