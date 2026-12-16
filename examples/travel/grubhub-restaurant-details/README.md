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
  "restaurant_id": "1090397",
  "name": "Joe's Pizza (The Greenwich Village Institution)",
  "url": "https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397",
  "brand_name": "Joe's Pizza Montauk Hwy",
  "cuisines": [
    "Italian",
    "Lunch",
    "Must Try",
    "Pizza"
  ],
  "rating": 4.9,
  "rating_count": 4867,
  "rating_facets": [
    {
      "name": "Delivery Speed",
      "positive_percent": 96.1,
      "responses": 2900
    },
    {
      "name": "Order Accuracy",
      "positive_percent": 96.3,
      "responses": 3919
    },
    {
      "name": "Food Quality",
      "positive_percent": 93.8,
      "responses": 3877
    }
  ],
  "price_level": 3,
  "address": {
    "full": "124 Fulton St, New York, NY 10038",
    "street": "124 Fulton St",
    "city": "New York",
    "state": "NY",
    "postal_code": "10038",
    "country": "USA"
  },
  "latitude": 40.7100563,
  "longitude": -74.00765229,
  "phone": "+1 555-0100",
  "time_zone": "America/New_York",
  "open_now": false,
  "open_for_delivery": false,
  "open_for_pickup": false,
  "offers_delivery": true,
  "offers_pickup": true,
  "delivery_hours": [
    {
      "day": "Monday",
      "open": "10:00",
      "close": "03:15"
    },
    {
      "day": "Tuesday",
      "open": "10:00",
      "close": "03:15"
    },
    {
      "day": "Wednesday",
      "open": "10:00",
      "close": "03:15"
    }
  ],
  "pickup_hours": [
    {
      "day": "Monday",
      "open": "10:00",
      "close": "02:05"
    },
    {
      "day": "Tuesday",
      "open": "10:00",
      "close": "02:05"
    },
    {
      "day": "Wednesday",
      "open": "10:00",
      "close": "02:05"
    }
  ],
  "delivery_time_minutes": {
    "min": 30,
    "max": 40
  },
  "pickup_time_minutes": {
    "min": 15,
    "max": 25
  },
  "delivery_fee": 2.99,
  "order_minimum": 0.0,
  "sales_tax_percent": 8.875,
  "accepts_cash": false,
  "accepts_credit_card": true,
  "grubhub_plus": true,
  "is_new": false,
  "alcohol_available": false,
  "logo": "https://res.cloudinary.com/grubhub/image/upload/v1503441791/daeprlnq7zadujabmmtx.png",
  "images": [
    "https://media-cdn.grubhub.com/image/upload/daeprlnq7zadujabmmtx.png",
    "https://media-cdn.grubhub.com/image/upload/cubuwh4snp9k5vvdu1fi.png",
    "https://media-cdn.grubhub.com/image/upload/w0hnyhyiojn5r8txdwjf.jpg"
  ],
  "menu_item_count": 18,
  "menu": [
    {
      "category_id": "5019731",
      "name": "Pies",
      "description": "",
      "items": [
        {
          "item_id": "44928574",
          "name": "Plain Cheese Pie with Half Topping",
          "description": "Includes one half topping.",
          "price": 30.0,
          "max_price": 82.0,
          "currency": "USD",
          "popular": true,
          "available": true,
          "image": "https://media-cdn.grubhub.com/image/upload/lhvltgtqc4e4xeqezhel.jpg"
        },
        {
          "item_id": "43088592",
          "name": "Fresh Mozzarella Pie",
          "description": "8 slices.",
          "price": 32.0,
          "max_price": 58.0,
          "currency": "USD",
          "popular": false,
          "available": true,
          "image": "https://media-cdn.grubhub.com/image/upload/tjufyp6psacgjgrmxr2v.jpg"
        }
      ]
    },
    {
      "category_id": "5019733",
      "name": "Drinks",
      "description": "",
      "items": [
        {
          "item_id": "43088605",
          "name": "20 oz. Soda",
          "description": "",
          "price": 3.5,
          "max_price": null,
          "currency": "USD",
          "popular": false,
          "available": true,
          "image": ""
        },
        {
          "item_id": "43088608",
          "name": "Snapple",
          "description": "",
          "price": 3.5,
          "max_price": null,
          "currency": "USD",
          "popular": false,
          "available": true,
          "image": ""
        }
      ]
    }
  ],
  "review_count": 96,
  "reviews": [
    {
      "review_id": "87d59ca2-d605-11f1-9ca3-bb982bbb4285",
      "author": "Caio",
      "rating": 1,
      "date": "2026-11-01T15:04:26Z",
      "text": "It took 3 hours to deliver…",
      "items_ordered": [
        "Plain Cheese Pie with 2 Toppings",
        "Plain Cheese Pie With 3 Toppings"
      ],
      "reviewer_review_count": 5
    },
    {
      "review_id": "4eb56710-bf31-11f1-a711-c91d40d844ab",
      "author": "Joel",
      "rating": 1,
      "date": "2026-10-03T13:49:52Z",
      "text": "Very disappointing the pepperoni were brown and not baked well and the pizza didn’t taste very good. I was quite surprised since Joe’s has such a good reputation.",
      "items_ordered": [
        "Plain Cheese Pie with 1 Topping"
      ],
      "reviewer_review_count": 4
    },
    {
      "review_id": "fbd0b0a0-aea9-11f1-b0a1-3d7ea6a91abf",
      "author": "Perry",
      "rating": 5,
      "date": "2026-09-12T13:00:52Z",
      "text": "Best pizza in the hood",
      "items_ordered": [
        "Plain Cheese Pie With 3 Toppings"
      ],
      "reviewer_review_count": 11
    }
  ],
  "time_taken": 0.84,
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
