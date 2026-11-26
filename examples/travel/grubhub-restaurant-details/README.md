# Grubhub Restaurant Details API: Python example

Get a Grubhub restaurant from its URL, including cuisines, rating and rating breakdown, price level, address and coordinates, phone, delivery and pickup hours, fees and order minimum, the full menu with prices and photos, and recent customer reviews.

A working Python example for the DataGuru **Grubhub Restaurant Details API**, a Grubhub scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/grubhub-restaurant-details/
- Documentation: https://dataguru.cc/documentation/grubhub-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/grubhub/restaurants/details`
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
| `restaurant_url` | string | yes | Full Grubhub restaurant URL (e.g. https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397). |

## Response

Top-level fields: `restaurant_id`, `name`, `url`, `brand_name`, `cuisines`, `rating`, `rating_count`, `rating_facets`, `price_level`, `address`, `latitude`, `longitude`, `phone`, `time_zone`, `open_now`, `open_for_delivery`, `open_for_pickup`, `offers_delivery`, `offers_pickup`, `delivery_hours`, `pickup_hours`, `delivery_time_minutes`, `pickup_time_minutes`, `delivery_fee`, `order_minimum`, `sales_tax_percent`, `accepts_cash`, `accepts_credit_card`, `grubhub_plus`, `is_new`, `alcohol_available`, `logo`, `images`, `menu_item_count`, `menu`, `review_count`, `reviews`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "restaurant_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "brand_name": "string",
  "cuisines": [
    "string"
  ],
  "rating": 0.0,
  "rating_count": 0,
  "rating_facets": [
    {
      "name": "string",
      "positive_percent": 0.0,
      "responses": 0
    }
  ],
  "price_level": 0,
  "address": {
    "full": "string",
    "street": "string",
    "city": "string",
    "state": "string",
    "postal_code": "string",
    "country": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "phone": "string",
  "time_zone": "string",
  "open_now": false,
  "open_for_delivery": false,
  "open_for_pickup": false,
  "offers_delivery": false,
  "offers_pickup": false,
  "delivery_hours": [
    {
      "day": "string",
      "open": "string",
      "close": "string"
    }
  ],
  "pickup_hours": [
    {
      "day": "string",
      "open": "string",
      "close": "string"
    }
  ],
  "delivery_time_minutes": {
    "min": 0,
    "max": 0
  },
  "pickup_time_minutes": {
    "min": 0,
    "max": 0
  },
  "delivery_fee": 0.0,
  "order_minimum": 0.0,
  "sales_tax_percent": 0.0,
  "accepts_cash": false,
  "accepts_credit_card": false,
  "grubhub_plus": false,
  "is_new": false,
  "alcohol_available": false,
  "logo": "string",
  "images": [
    "string"
  ],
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
          "max_price": 0.0,
          "currency": "USD",
          "popular": false,
          "available": false,
          "image": "string"
        }
      ]
    }
  ],
  "review_count": 0,
  "reviews": [
    {
      "review_id": "1234567890",
      "author": "string",
      "rating": 0,
      "date": "2026-01-01T12:00:00Z",
      "text": "string",
      "items_ordered": [
        "string"
      ],
      "reviewer_review_count": 0
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Grubhub Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/grubhub/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
