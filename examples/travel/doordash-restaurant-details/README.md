# DoorDash Restaurant Details API: Python example

Get a DoorDash restaurant from its URL, including cuisine tags, rating and review count, price level, address and coordinates, phone, website, opening and delivery hours, ordering status, service options, photos, the full menu with prices and photos, and recent reviews.

A working Python example for the DataGuru **DoorDash Restaurant Details API**, a DoorDash scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/doordash-restaurant-details/
- Documentation: https://dataguru.cc/documentation/doordash-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/doordash/restaurants/details`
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
| `restaurant_url` | string | yes | Full DoorDash restaurant URL (e.g. https://www.doordash.com/store/starbelly-san-francisco-2324/). |

## Response

Top-level fields: `store_id`, `name`, `url`, `description`, `summary`, `tags`, `rating`, `review_count`, `review_count_display`, `price_level`, `price_range`, `currency`, `timezone`, `address`, `latitude`, `longitude`, `phone`, `website`, `is_open`, `status_text`, `hours`, `delivery_hours`, `offers_delivery`, `offers_pickup`, `offers_group_order`, `offers_catering`, `offers_scheduling`, `dashpass_partner`, `business`, `city_url`, `images`, `photo_count`, `menu_name`, `menu_hours`, `menu_item_count`, `menu`, `reviews`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "store_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "description": "string",
  "summary": "string",
  "tags": [
    "string"
  ],
  "rating": 0.0,
  "review_count": 0,
  "review_count_display": "string",
  "price_level": 0,
  "price_range": "string",
  "currency": "USD",
  "timezone": "string",
  "address": {
    "full": "string",
    "street": "string",
    "city": "string",
    "state": "string",
    "country": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "phone": "string",
  "website": "string",
  "is_open": false,
  "status_text": "string",
  "hours": [
    {
      "day": "string",
      "hours": [
        "string"
      ]
    }
  ],
  "delivery_hours": [
    {
      "day": "string",
      "hours": [
        "string"
      ]
    }
  ],
  "offers_delivery": false,
  "offers_pickup": false,
  "offers_group_order": false,
  "offers_catering": false,
  "offers_scheduling": false,
  "dashpass_partner": false,
  "business": {
    "id": "1234567890",
    "name": "string",
    "url": "https://example.com/..."
  },
  "city_url": "https://example.com/...",
  "images": [
    "string"
  ],
  "photo_count": 0,
  "menu_name": "string",
  "menu_hours": "string",
  "menu_item_count": 0,
  "menu": [
    {
      "category_id": "1234567890",
      "name": "string",
      "description": "string",
      "items": [
        {
          "item_id": "1234567890",
          "name": "string",
          "description": "string",
          "price": 0.0,
          "price_text": "string",
          "original_price_text": "string",
          "image": "string",
          "callout": "string",
          "rating": "string",
          "dietary_tags": [
            "string"
          ]
        }
      ]
    }
  ],
  "reviews": [
    {
      "author": "string",
      "rating": 0,
      "text": "string"
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "DoorDash Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/doordash/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.doordash.com/store/starbelly-san-francisco-2324/"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
