# Kayak Stay Details API: Python example

Retrieve hotel rooms, amenities, guest reviews, nearby attractions, and policies from Kayak.

A working Python example for the DataGuru **Kayak Stay Details API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-stay-details/
- Documentation: https://dataguru.cc/documentation/kayak-stay-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/stays/details`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Kayak Stays Search](../../travel/kayak-stays-search/) to find a `hotel_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `hotel_url` | string | yes | Full Kayak hotel .ksp URL |

## Response

Top-level fields: `name`, `url`, `canonical_url`, `star_rating`, `address`, `telephone`, `price_range`, `geo`, `description`, `photos`, `room_deals`, `structured_rooms`, `amenities_count`, `amenities`, `reviews_summary`, `reviews`, `nearby_attractions`, `attractions_geo`, `policies`, `location_facts`, `seasonal_pricing`, `nearby_hotels`, `faqs`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "name": "Hyatt Place New York/Chelsea",
  "url": "https://www.kayak.com/New-York-Hotels-Hyatt-Place-New-York-Chelsea.7217408.ksp",
  "canonical_url": "https://www.kayak.com/New-York-Hotels-Hyatt-Place-New-York-Chelsea.7217408.ksp",
  "star_rating": "4 stars",
  "address": "140 West 24th Street, New York, NY 10011",
  "telephone": "+1 555-0100",
  "price_range": "$127 per night (Latest starting price for this hotel)",
  "geo": {},
  "description": "Luxurious Accommodations\\nHyatt Place New York Chelsea offers modern rooms with flat-screen TVs, private bathrooms, and air conditioning. Convenient Amenities\\nGuests can enjoy the on-property Restaurant and Bar, 24-hour fitness centre, business centre, and a 24-hour Market offering drinks and snacks. Prime Location\\nLocated just 3 km from the United Nations Headquarters and 7 km from the…",
  "photos": [
    {
      "@type": "ImageObject",
      "contentUrl": "https://content.r9cdn.net/rimg/himg/88/f2/94/ice-7217408-90d365-505574.jpg?width=500&height=350&crop=true&caller=HotelDetailsPage",
      "description": "Hyatt Place New York/Chelsea - New York - Bedroom"
    },
    {
      "@type": "ImageObject",
      "contentUrl": "https://content.r9cdn.net/rimg/himg/49/3b/18/ice-7217408-4ee0fc-628781.jpg?width=500&height=350&crop=true&caller=HotelDetailsPage",
      "description": "Hyatt Place New York/Chelsea - New York"
    },
    {
      "@type": "ImageObject",
      "contentUrl": "https://content.r9cdn.net/rimg/himg/a8/36/38/ice-7217408-0090cd-813443.jpg?width=500&height=350&crop=true&caller=HotelDetailsPage",
      "description": "Hyatt Place New York/Chelsea - New York"
    }
  ],
  "room_deals": [
    {
      "room_name": "Double room",
      "price": 126.96,
      "currency": "USD",
      "availability": "InStock"
    },
    {
      "room_name": "King room",
      "price": 175.97,
      "currency": "USD",
      "availability": "InStock"
    },
    {
      "room_name": "Standard room",
      "price": 203,
      "currency": "USD",
      "availability": "InStock"
    }
  ],
  "structured_rooms": [
    {
      "room_name": "Double room",
      "price": 126.96,
      "currency": "USD",
      "availability": "InStock"
    },
    {
      "room_name": "King room",
      "price": 175.97,
      "currency": "USD",
      "availability": "InStock"
    },
    {
      "room_name": "Standard room",
      "price": 203,
      "currency": "USD",
      "availability": "InStock"
    }
  ],
  "amenities_count": 10,
  "amenities": [
    "Fitness center",
    "Restaurant",
    "Bar/Lounge",
    "Free Wi-Fi",
    "Tea/coffee maker"
  ],
  "reviews_summary": {
    "score": "8.1",
    "rating_label": "Very good",
    "total_ratings": "10300 verified ratings",
    "rating_breakdown": {
      "Wonderful": "4114",
      "Very good": "2819",
      "Good": "1541",
      "Okay": "651",
      "Fair": "463",
      "Mediocre": "255",
      "Poor": "456"
    },
    "ai_summary": "Guests consistently praised the hotel's central location, proximity to major attractions and public transport, and the impressive city views from many rooms. Friendly and helpful staff were frequently highlighted as a positive aspect. However, many guests found the rooms to be very small, especially for the price, and several reviews mentioned issues with the elevators, including long wait times…",
    "category_scores": {
      "Location": "10",
      "Service": "9.0",
      "Elevators": "1.5",
      "Breakfast": "1.0",
      "Room Size": "0.5",
      "/10": "8"
    }
  },
  "reviews": [
    {
      "author": "Courtney",
      "rating": 80,
      "best_rating": 100,
      "review_body": "This was the perfect location. Right near the F train so easy to get around. Everyone was very nice. The hotel was not bad by any means and we got a great deal to stay there. We even requested the top floor (45th!) and it was perfect. I would say the only downside was the bed was very short. I am 5'4\" and once I laid my head on the pillow, my toes were hanging off the bed. But besides that it was…"
    },
    {
      "author": "Kashiup Pravin",
      "rating": 80,
      "best_rating": 100,
      "review_body": "Central to everything"
    },
    {
      "author": "Frank",
      "rating": 60,
      "best_rating": 100,
      "review_body": "Good location, bad breakfast"
    }
  ],
  "nearby_attractions": [],
  "attractions_geo": [
    {
      "name": "Koreatown",
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 40.747720691787386,
        "longitude": -73.98766305291747
      }
    },
    {
      "name": "Madison Square Garden",
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 40.75027982321253,
        "longitude": -73.99283619867248
      }
    },
    {
      "name": "Empire State Building",
      "geo": {
        "@type": "GeoCoordinates",
        "latitude": 40.74855,
        "longitude": -73.98574
      }
    }
  ],
  "policies": {},
  "location_facts": {
    "distance_to_city_center": "0.9 mi",
    "nearest_airport": "New York LaGuardia",
    "distance_to_airport": "6.7 mi"
  },
  "seasonal_pricing": {
    "low_season": "February",
    "high_season": "December",
    "average_price_weeknight": "$403",
    "average_price_weekend_night": "$346"
  },
  "nearby_hotels": [
    {
      "name": "Motto by Hilton New York City Chelsea",
      "url": "https://www.kayak.com/New-York-Hotels-Motto-by-Hilton-New-York-City-Chelsea.7755294.ksp"
    },
    {
      "name": "Hampton Inn Manhattan-Chelsea",
      "url": "https://www.kayak.com/New-York-Hotels-Hampton-Inn-Manhattan-Chelsea.64800.ksp"
    },
    {
      "name": "Renaissance New York Chelsea Hotel",
      "url": "https://www.kayak.com/New-York-Hotels-Renaissance-New-York-Chelsea-Hotel.4255044.ksp"
    }
  ],
  "faqs": [
    {
      "question": "Where is Hyatt Place New York/Chelsea located?",
      "answer": "Hyatt Place New York/Chelsea is located at 140 West 24th Street in Chelsea, 0.9 miles from the center of New York. Koreatown is the closest landmark to Hyatt Place New York/Chelsea."
    },
    {
      "question": "When is check-in time and check-out time at Hyatt Place New York/Chelsea?",
      "answer": "Check-in time is 3:00 PM and check-out time is 12:00 PM at Hyatt Place New York/Chelsea."
    },
    {
      "question": "Does Hyatt Place New York/Chelsea offer free Wi-Fi?",
      "answer": "Yes, Hyatt Place New York/Chelsea offers free Wi-Fi."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Stay Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/stays/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hotel_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
