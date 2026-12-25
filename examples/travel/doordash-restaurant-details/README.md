# DoorDash Restaurant Details API: Python example

Get a DoorDash restaurant from its URL, including cuisine tags, rating and review count, price level, address and coordinates, phone, website, opening and delivery hours, ordering status, service options, photos, the full menu with prices and photos, and recent reviews.

A working Python example for the DataGuru **DoorDash Restaurant Details API**, a DoorDash scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/doordash-restaurant-details/
- Documentation: https://dataguru.cc/documentation/doordash-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/doordash/restaurants/details`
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
| `restaurant_url` | string | yes | Full DoorDash restaurant URL (e.g. https://www.doordash.com/store/starbelly-san-francisco-2324/). |

## Response

Top-level fields: `store_id`, `name`, `url`, `description`, `summary`, `tags`, `rating`, `review_count`, `review_count_display`, `price_level`, `price_range`, `currency`, `timezone`, `address`, `latitude`, `longitude`, `phone`, `website`, `is_open`, `status_text`, `hours`, `delivery_hours`, `offers_delivery`, `offers_pickup`, `offers_group_order`, `offers_catering`, `offers_scheduling`, `dashpass_partner`, `business`, `city_url`, `images`, `photo_count`, `menu_name`, `menu_hours`, `menu_item_count`, `menu`, `reviews`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "store_id": "2324",
  "name": "Starbelly",
  "url": "https://www.doordash.com/store/starbelly-san-francisco-2324/",
  "description": "New American-Italian",
  "summary": "Pizza, Fried Chicken, Spaghetti",
  "tags": [
    "American (New)",
    "Beer",
    "Dinner",
    "Pizza",
    "Breakfast & Brunch"
  ],
  "rating": 4.7,
  "review_count": 2483,
  "review_count_display": "2k+",
  "price_level": 2,
  "price_range": "$$",
  "currency": "USD",
  "timezone": "US/Pacific",
  "address": {
    "full": "3583 16th Street, San Francisco, CA 94114, USA",
    "street": "3583 16th Street",
    "city": "San Francisco",
    "state": "CA",
    "country": "US"
  },
  "latitude": 37.764165,
  "longitude": -122.432617,
  "phone": "+1 555-0100",
  "website": "https://www.starbellysf.com/",
  "is_open": false,
  "status_text": "",
  "hours": [
    {
      "day": "Monday",
      "hours": [
        "11:30 AM - 9 PM"
      ]
    },
    {
      "day": "Tuesday",
      "hours": [
        "11:30 AM - 9 PM"
      ]
    },
    {
      "day": "Wednesday",
      "hours": [
        "11:30 AM - 9 PM"
      ]
    }
  ],
  "delivery_hours": [
    {
      "day": "Monday",
      "hours": [
        "11:30 AM - 8:40 PM"
      ]
    },
    {
      "day": "Tuesday",
      "hours": [
        "11:30 AM - 8:40 PM"
      ]
    },
    {
      "day": "Wednesday",
      "hours": [
        "11:30 AM - 8:40 PM"
      ]
    }
  ],
  "offers_delivery": true,
  "offers_pickup": true,
  "offers_group_order": true,
  "offers_catering": false,
  "offers_scheduling": true,
  "dashpass_partner": true,
  "business": {
    "id": "2120",
    "name": "Starbelly",
    "url": "https://www.doordash.com/business/starbelly-2120/"
  },
  "city_url": "https://www.doordash.com/food-delivery/san-francisco-ca-restaurants/",
  "images": [
    "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/restaurant/cover/Starbelly.png",
    "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/restaurant/cover_square/e1969e97-a4aa-42c2-bcf1-b55054d9aee3.png",
    "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/store/header/2120.jpg",
    "https://img.cdn4dd.com/u/media/290656b8-6c58-44cf-ad1a-9f99959777f7-npp.jpg",
    "https://img.cdn4dd.com/u/media/e94146d9-47b7-449a-b471-9dff3e8e0b2e-npp.jpg"
  ],
  "photo_count": 13,
  "menu_name": "Full Menu",
  "menu_hours": "11:30 AM - 8:40 PM",
  "menu_item_count": 8,
  "menu": [
    {
      "category_id": "popular-items",
      "name": "Most Ordered",
      "description": "The most commonly ordered items and dishes from this store",
      "items": [
        {
          "item_id": "19491969700",
          "name": "COCA COLA",
          "description": "Mexican coke",
          "price": 5.0,
          "price_text": "$5.00",
          "original_price_text": "",
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/8ac24e79-791e-4b2d-b550-9db5c402a7d2-retina-large.png",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        }
      ]
    },
    {
      "category_id": "category-155082755",
      "name": "Na Bev",
      "description": "",
      "items": [
        {
          "item_id": "44646895891",
          "name": "COKE ZERO",
          "description": "A refreshing cola with zero sugar, offering the classic taste of Coca-Cola without the calories.",
          "price": 5.0,
          "price_text": "$5.00",
          "original_price_text": "",
          "image": "",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        },
        {
          "item_id": "19491969700",
          "name": "COCA COLA",
          "description": "Mexican coke",
          "price": 5.0,
          "price_text": "$5.00",
          "original_price_text": "",
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,width=1200,height=672,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/8ac24e79-791e-4b2d-b550-9db5c402a7d2-retina-large.png",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        }
      ]
    },
    {
      "category_id": "category-424662085",
      "name": "For To Go Orders",
      "description": "",
      "items": [
        {
          "item_id": "45006752884",
          "name": "UTENSILS & NAPKINS",
          "description": "Add 1 set per person",
          "price": 0.25,
          "price_text": "$0.25",
          "original_price_text": "",
          "image": "",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        },
        {
          "item_id": "45006752885",
          "name": "DRINKING STRAW",
          "description": "",
          "price": 0.0,
          "price_text": "",
          "original_price_text": "",
          "image": "",
          "callout": "",
          "rating": "",
          "dietary_tags": []
        }
      ]
    }
  ],
  "reviews": [
    {
      "author": "Lizzie W",
      "rating": 5,
      "text": "Always amazing I love starbelly when i want to treat myself and really enjoy dinner but PLEASE bring back the garlicky squash dumplings from the fall those were some of the best things I've ever had"
    },
    {
      "author": "Lilbees B",
      "rating": 1,
      "text": "I was really excited to order in the new Starbelly salad. I had taken people to eat there a week prior and absolutely loved the salad and the food. This salad was awful. $22 dollars for a clump of mixed greens, barely a teaspoon or f feta, slimy pickled onions, a sprinkle of pepitos and a particularly unappetizing wayward old brown romain lettuce core. I won't be ordering in again. What a…"
    },
    {
      "author": "Oleg P",
      "rating": 2,
      "text": "Food arrived on time and warm. Chicken was not possible to eat due to salt concentration.\nBread was packaged into a plastic ball like trash.\nLast time I am having food at this place."
    }
  ],
  "time_taken": 6.5,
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
