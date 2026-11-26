# Uber Eats Restaurant Details API: Python example

Get an Uber Eats restaurant from its URL, including cuisines, rating and review count, price level, address and coordinates, phone, opening hours, ordering status, dining modes, photos, the full menu with prices, descriptions and photos, and recent reviews.

A working Python example for the DataGuru **Uber Eats Restaurant Details API**, a Uber Eats scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/ubereats-restaurant-details/
- Documentation: https://dataguru.cc/documentation/ubereats-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/ubereats/restaurants/details`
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
| `restaurant_url` | string | yes | Full Uber Eats store URL (e.g. https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw). |

## Response

Top-level fields: `store_id`, `name`, `url`, `rating`, `review_count`, `review_count_display`, `price_level`, `cuisines`, `chain_name`, `address`, `latitude`, `longitude`, `phone`, `is_open`, `is_orderable`, `status_text`, `hours`, `dining_modes`, `currency`, `image`, `images`, `featured_items`, `menu_item_count`, `menu`, `reviews`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "store_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "rating": 0.0,
  "review_count": 0,
  "review_count_display": "string",
  "price_level": 0,
  "cuisines": [
    "string"
  ],
  "chain_name": "string",
  "address": {
    "full": "string",
    "street": "string",
    "city": "string",
    "state": "string",
    "postal_code": "string",
    "country": "string",
    "neighborhood": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "phone": "string",
  "is_open": false,
  "is_orderable": false,
  "status_text": "string",
  "hours": [
    {
      "days": "string",
      "periods": [
        {
          "open": "string",
          "close": "string",
          "title": "string"
        }
      ]
    }
  ],
  "dining_modes": [
    "string"
  ],
  "currency": "USD",
  "image": "string",
  "images": [
    "string"
  ],
  "featured_items": [
    "string"
  ],
  "menu_item_count": 0,
  "menu": [
    {
      "name": "string",
      "items": [
        {
          "item_id": "1234567890",
          "name": "string",
          "description": "string",
          "price": 0.0,
          "price_text": "string",
          "section": "string",
          "image": "string",
          "sold_out": false,
          "available": false,
          "has_options": false
        }
      ]
    }
  ],
  "reviews": [
    {
      "author": "string",
      "date": "2026-01-01T12:00:00Z",
      "text": "string"
    }
  ],
  "time_taken": 0.0,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Uber Eats Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ubereats/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
