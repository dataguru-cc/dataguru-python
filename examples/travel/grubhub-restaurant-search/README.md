# Grubhub Restaurant Search API: Python example

Find Grubhub restaurants delivering to (or offering pickup near) a US address or coordinates, optionally for a cuisine, dish or name, with ratings, price level, cuisines, address, coordinates, distance, delivery time, fees and order minimum.

A working Python example for the DataGuru **Grubhub Restaurant Search API**, a Grubhub scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/grubhub-restaurant-search/
- Documentation: https://dataguru.cc/documentation/grubhub-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/grubhub/restaurants/search`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `address` | string | no | US street address, ZIP code or "City, ST" to search around, e.g. "New York, NY" or "60601". Not needed when latitude and longitude are given. |
| `latitude` | number | no | Latitude of the search point, e.g. 40.7128. Use together with longitude instead of an address. |
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `20`. |
| `longitude` | number | no | Longitude of the search point, e.g. -74.006. Use together with latitude instead of an address. |
| `order_method` | string | no | "delivery" for restaurants that deliver to the location, "pickup" for restaurants nearby offering pickup. Default: `delivery`. |
| `query` | string | no | Optional cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "tacos". Leave empty to list nearby restaurants. |

## Response

Top-level fields: `location`, `latitude`, `longitude`, `query`, `order_method`, `total_results`, `count`, `restaurants`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location": "New York, NY",
  "latitude": 40.71277618,
  "longitude": -74.00597382,
  "query": "pizza",
  "order_method": "delivery",
  "total_results": 67,
  "count": 20,
  "restaurants": [
    {
      "restaurant_id": "8185328",
      "name": "Famous Calabria Pizza",
      "url": "https://www.grubhub.com/restaurant/famous-calabria-pizza-27-saint-james-pl-new-york/8185328",
      "rating": 5.0,
      "rating_count": 1360,
      "price_level": 3,
      "cuisines": [
        "Pizza",
        "Breakfast",
        "Pasta",
        "Salads",
        "Sandwiches"
      ],
      "description": "",
      "address": {
        "street": "27 Saint James Pl",
        "city": "New York",
        "state": "NY",
        "postal_code": "10038"
      },
      "latitude": 40.7119522,
      "longitude": -73.99932099,
      "phone": "+1 555-0100",
      "distance_miles": 0.35,
      "delivery_time_minutes": {
        "min": 45,
        "max": 55
      },
      "pickup_time_minutes": 10,
      "delivery_fee": 0.0,
      "delivery_minimum": 20.0,
      "offers_delivery": true,
      "offers_pickup": true,
      "open_now": true,
      "next_open_at": "",
      "next_closed_at": "2026-12-16T01:30:00.000Z",
      "grubhub_plus": true,
      "coupons_available": false,
      "rating_facets": [
        {
          "name": "Delivery Speed",
          "positive_percent": 95.9,
          "responses": 832
        },
        {
          "name": "Order Accuracy",
          "positive_percent": 96.2,
          "responses": 1132
        }
      ],
      "logo": "https://media-cdn.grubhub.com/image/upload/v1768249308/x9o5x754onjypksyssox.png",
      "image": "https://res.cloudinary.com/grubhub/image/upload/wwz7pyd081rgkkggytbb.jpg",
      "time_zone": "America/New_York",
      "position": 1
    },
    {
      "restaurant_id": "4796544",
      "name": "Ledo Pizza",
      "url": "https://www.grubhub.com/restaurant/ledo-pizza-243-west-38th-street-new-york/4796544",
      "rating": 4.16,
      "rating_count": 348,
      "price_level": 3,
      "cuisines": [
        "Pizza",
        "Bowls",
        "Hamburgers",
        "Salads",
        "Subs"
      ],
      "description": "",
      "address": {
        "street": "243 West 38th Street",
        "city": "New York",
        "state": "NY",
        "postal_code": "10018"
      },
      "latitude": 40.75429153,
      "longitude": -73.99023438,
      "phone": "+1 555-0100",
      "distance_miles": 2.98,
      "delivery_time_minutes": {
        "min": 34,
        "max": 49
      },
      "pickup_time_minutes": 10,
      "delivery_fee": 0.0,
      "delivery_minimum": 10.0,
      "offers_delivery": true,
      "offers_pickup": true,
      "open_now": false,
      "next_open_at": "2026-12-15T15:00:00.000Z",
      "next_closed_at": "",
      "grubhub_plus": false,
      "coupons_available": false,
      "rating_facets": [
        {
          "name": "Delivery Speed",
          "positive_percent": 91.0,
          "responses": 122
        },
        {
          "name": "Order Accuracy",
          "positive_percent": 96.3,
          "responses": 191
        }
      ],
      "logo": "https://media-cdn.grubhub.com/image/upload/v1665044586/pjaqzgsbv0gzq5glv7fx.png",
      "image": "https://res.cloudinary.com/grubhub/image/upload/fzdajcybjgauh5gqoeah.jpg",
      "time_zone": "America/New_York",
      "position": 3
    },
    {
      "restaurant_id": "2151287",
      "name": "Eataly NYC Downtown",
      "url": "https://www.grubhub.com/restaurant/eataly-nyc-downtown-101-liberty-st-floor-3-new-york/2151287",
      "rating": 4.74,
      "rating_count": 576,
      "price_level": 3,
      "cuisines": [
        "Pizza",
        "Italian",
        "Dessert",
        "Pasta",
        "Salads"
      ],
      "description": "",
      "address": {
        "street": "101 Liberty St Floor 3",
        "city": "New York",
        "state": "NY",
        "postal_code": "10006"
      },
      "latitude": 40.71006393,
      "longitude": -74.01197815,
      "phone": "+1 555-0100",
      "distance_miles": 0.37,
      "delivery_time_minutes": {
        "min": 24,
        "max": 39
      },
      "pickup_time_minutes": 15,
      "delivery_fee": 0.0,
      "delivery_minimum": 0.0,
      "offers_delivery": true,
      "offers_pickup": true,
      "open_now": true,
      "next_open_at": "",
      "next_closed_at": "2026-12-16T02:15:00.000Z",
      "grubhub_plus": true,
      "coupons_available": false,
      "rating_facets": [
        {
          "name": "Delivery Speed",
          "positive_percent": 89.7,
          "responses": 272
        },
        {
          "name": "Order Accuracy",
          "positive_percent": 90.6,
          "responses": 457
        }
      ],
      "logo": "https://media-cdn.grubhub.com/image/upload/v1589398910/i8iojoejxfh1midth5d7.jpg",
      "image": "https://res.cloudinary.com/grubhub/image/upload/dlrbsoppwzelghbyspf0.jpg",
      "time_zone": "America/New_York",
      "position": 4
    }
  ],
  "time_taken": 1.32,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Grubhub Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/grubhub/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizza", "address": "New York, NY"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
