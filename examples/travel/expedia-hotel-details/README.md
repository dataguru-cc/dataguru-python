# Expedia Hotel Details API: Python example

Get an Expedia property from its URL, including star rating, address and coordinates, guest rating and review count, description, amenities by category, policies and fees, nearby places, FAQs and photos.

A working Python example for the DataGuru **Expedia Hotel Details API**, a Expedia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/expedia-hotel-details/
- Documentation: https://dataguru.cc/documentation/expedia-hotel-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/expedia/hotels/details`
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
| `hotel_url` | string | yes | Full Expedia hotel URL (e.g. https://www.expedia.com/Paris-Hotels-Novotel-Paris-Centre-Bercy.h9732.Hotel-Information). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |

## Response

Top-level fields: `hotel_id`, `name`, `url`, `star_rating`, `address`, `latitude`, `longitude`, `rating`, `tagline`, `description`, `about`, `amenities`, `policies`, `important_information`, `location`, `faqs`, `photo_count`, `photo_categories`, `photos`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "hotel_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "star_rating": 0.0,
  "address": {
    "full": "string",
    "street": "string",
    "city": "string",
    "region": "string",
    "postal_code": "string",
    "country": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "rating": {
    "score": 0.0,
    "score_max": 0,
    "word": "string",
    "count": 0
  },
  "tagline": "string",
  "description": "string",
  "about": [
    "string"
  ],
  "amenities": [
    {
      "scope": "string",
      "category": "string",
      "items": [
        "string"
      ]
    }
  ],
  "policies": [
    {
      "title": "string",
      "items": [
        "string"
      ]
    }
  ],
  "important_information": [
    {
      "title": "string",
      "items": [
        "string"
      ]
    }
  ],
  "location": {
    "neighborhood_description": "string",
    "area": "string",
    "nearby": [
      {
        "name": "string",
        "distance": "string",
        "travel_time": "string"
      }
    ]
  },
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "photo_count": 0,
  "photo_categories": [
    {
      "name": "string",
      "count": 0
    }
  ],
  "photos": [
    {
      "url": "https://example.com/...",
      "thumbnail": "string",
      "description": "string"
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Expedia Hotel Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/expedia/hotels/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hotel_url": "https://www.expedia.com/Paris-Hotels-Novotel-Paris-Centre-Bercy.h9732.Hotel-Information"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
