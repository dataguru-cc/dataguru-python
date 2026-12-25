# Airbnb Property Details API: Python example

Get detailed listing info for an Airbnb home including title, price, bedrooms, rating, host, and amenities.

A working Python example for the DataGuru **Airbnb Property Details API**, a Airbnb scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/airbnb-details/
- Documentation: https://dataguru.cc/documentation/airbnb-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/details`
- Price: $0.0025 per successful request ($2.50 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Airbnb Search](../../travel/airbnb-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Airbnb listing URL or listing ID |

## Response

Top-level fields: `property_id`, `url`, `title`, `description`, `property_type`, `rating_metrics`, `guests_mention`, `first_page_reviews`, `property_attributes`, `location`, `host_or_hotel_management`, `photos`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "property_id": "49427482",
  "url": "https://www.airbnb.com/rooms/49427482",
  "title": "Super Mario's Sky Suite - Epic Universe 3 BD SUITE",
  "description": "Dec 15, 2026 · Entire condo · Welcome to your ultimate Nintendo getaway where every room is artfully and thoughtfully designed with a unique Super Mario theme. From custom decor...",
  "property_type": "Entire condo in Orlando, Florida",
  "rating_metrics": {
    "overall_rating": 4.96,
    "total_reviews": 205,
    "cleanliness_rating": 5.0,
    "accuracy_rating": 5.0,
    "check_in_rating": 5.0,
    "communication_rating": 4.9,
    "location_rating": 5.0,
    "value_rating": 4.9
  },
  "guests_mention": [
    {
      "mention": "Family",
      "count": 76
    },
    {
      "mention": "Pool",
      "count": 26
    },
    {
      "mention": "Decor",
      "count": 42
    }
  ],
  "first_page_reviews": [
    {
      "reviewer": "Alex",
      "location": "Austin, Texas",
      "rating": "5 stars",
      "stay_info": "2 weeks ago · Stayed with kids",
      "room_stayed": "",
      "comment": "We had an absolutely amazing 5-day stay at this condo! Everything exceeded our expectations—the place was spotless, super comfortable, and had everything we needed… We had an absolutely amazing 5-day stay at this condo! Everything exceeded our expectations—the place was spotless, super comfortable, and had everything we needed to feel right at home. Great location, smooth check-in, and wonderful…"
    },
    {
      "reviewer": "Christi",
      "location": "3 years on Airbnb",
      "rating": "5 stars",
      "stay_info": "6 days ago · Stayed a few nights",
      "room_stayed": "",
      "comment": "This condo was so cute & exceptionally clean! It was 15-20 mins from all the Disney parks, had food places, Publix, coffee, whatever you need within walking distance. Victor was so nice… This condo was so cute & exceptionally clean! It was 15-20 mins from all the Disney parks, had food places, Publix, coffee, whatever you need within walking distance. Victor was so nice & responsive! My boys…"
    },
    {
      "reviewer": "Ryan",
      "location": "Port Charlotte, Florida",
      "rating": "5 stars",
      "stay_info": "October 2026 · Stayed with kids",
      "room_stayed": "",
      "comment": "Amazing! The whole place was very well thought out for its Mario theme. Our 6 year old was so happy. Highly recommend."
    }
  ],
  "property_attributes": {
    "max_guest_capacity": 6,
    "bedroom_count": 3,
    "bed_count": 4,
    "bathroom_count": 2.0,
    "sleeping_arrangements": [
      {
        "room": "Bedroom 1",
        "beds": "1 king bed"
      },
      {
        "room": "Bedroom 2",
        "beds": "1 king bed"
      }
    ],
    "amenity_checklist": {
      "wifi": true,
      "pool": true,
      "kitchen": true,
      "hot_tub": false,
      "ev_charger": false,
      "air_conditioning": true,
      "free_parking": true,
      "dedicated_workspace": true
    },
    "all_amenities": [
      "Courtyard view",
      "Garden view",
      "Lake access",
      "Kitchen",
      "Wifi"
    ],
    "house_rules": [
      "Up to 6 overnight guests",
      "No pets",
      "No smoking: Including vaping and e-cigarettes",
      "No parties or events",
      "During the stay: Before checkout, please make sure all dishes are washed.\nTrash is picked up daily in the afternoon—simply place your trash in the large brown bin located just outside the front door. To help maintain cleanliness, please avoid leaving excessive trash. If there is more than one standard 13-gallon bag of trash, it is considered excessive and should be removed by the guest. Any…"
    ]
  },
  "location": {
    "display_location": "Orlando, Florida, United States"
  },
  "host_or_hotel_management": {
    "name": "Victor",
    "superhost": true,
    "verified": true,
    "response_rate_pct": 94,
    "response_time": "Responds within an hour",
    "years_hosting": 5,
    "total_reviews": 205,
    "rating": 4.96,
    "profile_picture": "https://a0.muscache.com/im/pictures/user/d0617159-6f25-4a52-a9d6-c6798cf3640d.jpg"
  },
  "photos": [
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/e0260f9f-8c89-41e7-a6ee-60c3ffa1bb9f.jpeg",
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/9a3a159b-d780-4e1b-ac2e-3e0869c9d8ae.jpeg",
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/f54a45e8-fbb9-49a5-b0a5-5f34dec44c1c.jpeg",
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/58830300-fd2e-4576-a173-98a6f1911247.jpeg",
    "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6NDk0Mjc0ODI=/original/ace444a9-13c2-40ca-893f-8e6b66f0165a.jpeg"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/details" \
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
