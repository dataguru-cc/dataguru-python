# Hotels.com Property Details API: Python example

Extract full hotel details, street address, coordinates, descriptions, languages, categorized amenities, highlights, nearby places, policies, room offers, and gallery photos from Hotels.com.

A working Python example for the DataGuru **Hotels.com Property Details API**, a Hotels.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/hotels-com-details/
- Documentation: https://dataguru.cc/documentation/hotels-com-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/details`
- Price: $0.0092 per successful request ($9.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Hotels.com Search](../../travel/hotels-com-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD); defaults to 14 days ahead if omitted |
| `check_out` | string | no | Check-out date (YYYY-MM-DD); defaults to 16 days ahead if omitted |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |
| `target` | string | yes | Full Hotels.com hotel URL, ho-prefixed slug, or numeric hotel ID |

## Response

Top-level fields: `hotel_id`, `name`, `url`, `check_in`, `check_out`, `star_rating`, `vip_access`, `address`, `coordinates`, `rating`, `rating_label`, `reviews_count`, `tagline`, `description`, `area_description`, `languages`, `top_amenities`, `amenities_by_category`, `all_amenities`, `highlights`, `nearby_places`, `policies`, `rooms`, `photos`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "hotel_id": "3236020",
  "name": "Holiday Inn Express Dubai Airport by IHG",
  "url": "https://www.hotels.com/ho338989/holiday-inn-express-dubai-airport-an-ihg-hotel-dubai-united-arab-emirates/",
  "check_in": "2026-12-29",
  "check_out": "2026-12-31",
  "star_rating": 3.0,
  "vip_access": false,
  "address": "Opp. Dubai Int'l Airport Terminal 3, PO Box 35257, Umm Ramool, Dubai",
  "coordinates": {
    "latitude": 25.242755,
    "longitude": 55.359604
  },
  "rating": 8.0,
  "rating_label": null,
  "reviews_count": 1531,
  "tagline": "Hotel with restaurant, near Dubai Festival City Mall",
  "description": "Located just 2.9 mi (4.6 km) from the airport, Holiday Inn Express Dubai Airport by IHG offers a free shuttle (available 24 hours). The restaurant is the perfect spot for a bite to eat, and after visiting the 24-hour fitness center for a workout, you can unwind with a drink at the bar/lounge. Also, Dubai Creek and Gold Souk are within a short drive. Fellow travelers say great things about the…",
  "area_description": "Near a metro station, Holiday Inn Express Dubai Airport by IHG is in Garhoud, a neighborhood in Dubai with good airport proximity. Gold Souk and City Centre Deira are worth checking out if shopping is on the agenda, while those wishing to experience the area's natural beauty can explore Dubai Creek and Jumeirah Beach. Museum of the Future and Global Village are not to be missed.",
  "languages": [
    "Arabic",
    "English",
    "Filipino",
    "French",
    "Hindi"
  ],
  "top_amenities": [
    "Airport transportation included",
    "Bar and lounge",
    "Restaurant",
    "Buffet breakfast included",
    "24-hour fitness center"
  ],
  "amenities_by_category": {
    "Internet": [
      "Available in all rooms: Free WiFi and wired internet",
      "Available in some public areas: Free WiFi"
    ],
    "Parking": [
      "Free self parking on site",
      "Wheelchair-accessible parking available"
    ],
    "Shuttle": [
      "24-hour free round-trip airport shuttle at scheduled times",
      "Free area shuttle",
      "Limo/town car service",
      "Guests must contact the property 48 hours prior to arrival for details"
    ],
    "Breakfast": [
      "Buffet breakfast included",
      "Served daily from 6 AM - 10 AM"
    ],
    "Food and drink": [
      "A bar/lounge",
      "A restaurant",
      "Snack bar/deli"
    ],
    "Restaurants on site": [
      "Onsite venue - This restaurant serves breakfast, lunch, and dinner."
    ],
    "Gym": [
      "24-hour fitness facility on site"
    ],
    "Pets": [
      "No pets or service animals"
    ],
    "Things to do": [
      "Billiards/pool table"
    ],
    "Family friendly": [
      "Babysitting (surcharge)",
      "Free area shuttle",
      "Grocery/convenience store",
      "In-room crib",
      "In-room refrigerator"
    ],
    "Conveniences": [
      "24-hour front desk",
      "ATM",
      "Free newspapers in lobby",
      "Gift shop/newsstand",
      "Grocery/convenience store"
    ],
    "Guest services": [
      "Concierge services",
      "Dry cleaning/laundry service",
      "Housekeeping (daily)",
      "Multilingual staff",
      "Tour and ticket assistance"
    ],
    "Business services": [
      "24-hour business center",
      "Meeting rooms"
    ],
    "Accessibility": [
      "If you have requests for specific accessibility needs, please contact the property using the information on the reservation confirmation received after booking.",
      "2 accessible parking spaces",
      "Assistive listening devices available",
      "Bathroom emergency pull cord",
      "Braille/raised signage"
    ],
    "More": [
      "5 floors",
      "Banquet hall",
      "Designated smoking areas"
    ]
  },
  "all_amenities": [
    "Available in all rooms: Free WiFi and wired internet",
    "Available in some public areas: Free WiFi",
    "Free self parking on site",
    "Wheelchair-accessible parking available",
    "24-hour free round-trip airport shuttle at scheduled times"
  ],
  "highlights": [
    {
      "title": "Highly rated by couples",
      "description": "This property received multiple high ratings from couples."
    },
    {
      "title": "Hassle-free airport shuttle",
      "description": "Enjoy seamless travel with a top-rated airport shuttle for easy transfers."
    },
    {
      "title": "24 hour airport shuttle available",
      "description": "A rare find - Convenient and round-the-clock airport shuttle service for easy travel."
    }
  ],
  "nearby_places": [
    {
      "name": "Dubai Creek",
      "category": "Place",
      "distance": "4 min drive"
    },
    {
      "name": "Dubai Tennis Stadium",
      "category": "Place",
      "distance": "4 min drive"
    },
    {
      "name": "Dubai Festival City Mall",
      "category": "Place",
      "distance": "5 min drive"
    }
  ],
  "policies": {
    "Hotel size": [
      "381 rooms",
      "Arranged over 5 floors"
    ],
    "Arriving/Leaving": [
      "Check-in start time: 2:00 PM; Check-in end time: anytime",
      "Contactless check-in available",
      "Express check-in/out available",
      "Minimum check-in age: 18",
      "Check-out time is noon"
    ],
    "Special check-in instructions": [
      "This property offers transfers from the airport; to arrange pick-up, guests must contact the property 48 hours prior to arrival, using the contact information on the booking confirmation",
      "Front desk staff will greet guests on arrival at the property",
      "Information provided by the property may be translated using automated translation tools",
      "Guests booked in breakfast included rate plans receive breakfast for up to 2 adults who are sharing a guestroom. Breakfast fees apply for additional guests."
    ],
    "Required at check-in": [
      "Credit card, debit card, or cash deposit required for incidental charges",
      "Government-issued photo ID may be required",
      "Minimum check-in age is 18"
    ],
    "Children": [
      "One child (17 years old and younger) stays free when occupying the parent or guardian's room, using existing bedding",
      "Babysitting*"
    ],
    "Pets": [
      "No pets or service animals allowed"
    ],
    "Internet": [
      "Free WiFi in public areas",
      "Free WiFi and wired internet access in rooms"
    ],
    "Parking": [
      "Free onsite self parking",
      "Wheelchair-accessible parking on site"
    ],
    "Transfers": [
      "Free airport shuttle (available 24 hours)*"
    ],
    "Offsite": [
      "Free area shuttle"
    ],
    "Other information": [
      "Designated smoking areas"
    ],
    "Accessibility": [
      "If you have requests for specific accessibility needs, please contact the property using the information on the reservation confirmation received after booking.",
      "Common areas",
      "Wheelchair accessible (may have limitations)",
      "Accessible parking spaces",
      "Assistive listening devices available"
    ]
  },
  "rooms": [
    {
      "name": "Standard Room, 1 King Bed with Sofa bed",
      "rating": 8.2,
      "nightly_price": "$152 nightly",
      "total_price": "$379 total",
      "cancellation_policy": "Non-Refundable",
      "specs": [
        "Free breakfast",
        "Free parking",
        "258 sq ft",
        "1 bedroom",
        "Sleeps 3"
      ]
    },
    {
      "name": "Standard Room",
      "rating": 8.4,
      "nightly_price": "$152 nightly",
      "total_price": "$379 total",
      "cancellation_policy": "Non-Refundable",
      "specs": [
        "Free breakfast",
        "Free parking",
        "1 bedroom",
        "Sleeps 2",
        "1 Twin Bed"
      ]
    },
    {
      "name": "Standard Room, 1 King Bed with Sofa bed, Smoking",
      "rating": null,
      "nightly_price": "$152 nightly",
      "total_price": "$379 total",
      "cancellation_policy": "Non-Refundable",
      "specs": [
        "Free breakfast",
        "Free parking",
        "258 sq ft",
        "1 bedroom",
        "Sleeps 3"
      ]
    }
  ],
  "photos": [
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/5935b904.jpg?impolicy=resizecrop&rw=1200&ra=fit",
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/17a9ced8.jpg?impolicy=resizecrop&rw=1200&ra=fit",
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/cf26b464.jpg?impolicy=resizecrop&rw=1200&ra=fit",
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/2d894f21.jpg?impolicy=resizecrop&rw=1200&ra=fit",
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/d59b901c.jpg?impolicy=resizecrop&rw=1200&ra=fit"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Hotels.com Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/hotels-com/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
