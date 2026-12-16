# Booking.com Hotel Search API: Python example

Search Booking.com for a destination and stay dates and get matching properties with prices for the stay, review scores, star ratings, locations, photos, room types and cancellation terms.

A working Python example for the DataGuru **Booking.com Hotel Search API**, a Booking.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/booking-hotel-search/
- Documentation: https://dataguru.cc/documentation/booking-hotel-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/search`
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
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Check-in date (YYYY-MM-DD). Defaults to 14 days from today. |
| `checkout` | string | no | Checkout date (YYYY-MM-DD). Defaults to one night after check-in; stays up to 30 nights. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `limit` | integer | no | Maximum number of properties to return (1-100). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore", "Paris" or "Times Square, New York". |
| `rooms` | integer | no | Number of rooms (default 1). |

## Response

Top-level fields: `search_parameters`, `destination`, `heading`, `total_results`, `returned_results`, `time_taken`, `properties`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_parameters": {
    "query": "Singapore",
    "checkin": "2026-12-29",
    "checkout": "2026-12-30",
    "nights": 1,
    "adults": 2,
    "rooms": 1,
    "currency": "USD",
    "location": "US",
    "limit": 25,
    "url": "https://www.booking.com/searchresults.html?ss=Singapore&checkin=2026-12-29&checkout=2026-12-30&group_adults=2&no_rooms=1&group_children=0&lang=en-us&selected_currency=USD"
  },
  "destination": {
    "name": "Singapore",
    "breadcrumbs": [
      "Singapore",
      "Singapore"
    ],
    "dest_id": "-73635",
    "dest_type": "CITY"
  },
  "heading": "Singapore: 425 properties found",
  "total_results": 425,
  "returned_results": 25,
  "properties": [
    {
      "position": 4,
      "hotel_id": "5998811",
      "name": "The Clan Hotel Singapore by Far East Hospitality",
      "url": "https://www.booking.com/hotel/sg/the-clan-singapore.html",
      "property_type_id": 204,
      "star_rating": 5,
      "review_score": 9.0,
      "review_score_word": "Wonderful",
      "review_count": 4950,
      "secondary_score": {
        "name": "Location",
        "score": 9.7
      },
      "address": "10 Cross Street",
      "city": "Singapore",
      "country_code": "sg",
      "display_location": "Downtown Singapore, Singapore",
      "distance_from_center": "0.6 miles from downtown",
      "public_transport": "Telok Ayer station is within 50 yards",
      "beach_distance": "",
      "latitude": 1.282487,
      "longitude": 103.849051,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/306215211.jpg?k=a5f7d4ea09586e4963469f17c544a41b8763dab65c76c1b2596e90271a611c3b&o=",
      "price": {
        "total": 225.77,
        "total_formatted": "$225.77",
        "per_night": 203.64,
        "per_night_formatted": "$203.64",
        "currency": "USD",
        "original_total": 318.28,
        "original_total_formatted": "$318.28",
        "excluded_charges": 21.91,
        "excluded_charges_formatted": "$21.91",
        "hotel_currency_total": 293.39,
        "hotel_currency": "SGD",
        "discounts": [
          {
            "name": "Late Escape Deal",
            "amount": "$42.97"
          },
          {
            "name": "Genius discount",
            "amount": "$31.83"
          }
        ]
      },
      "rooms": [
        "Deluxe Room"
      ],
      "free_cancellation": false,
      "free_cancellation_until": null,
      "no_prepayment": false,
      "meal_plan": "",
      "availability_message": "",
      "sold_out": false,
      "badges": [
        "HFC_ROOFTOP_POOL",
        "HFC_BEACH_CHAIRS_LOUNGERS",
        "HFC_ROOMSERVICE"
      ],
      "preferred_partner": true,
      "sponsored": false
    },
    {
      "position": 10,
      "hotel_id": "9027866",
      "name": "QT Singapore",
      "url": "https://www.booking.com/hotel/sg/telegraph-singapore.html",
      "property_type_id": 204,
      "star_rating": 5,
      "review_score": 9.0,
      "review_score_word": "Wonderful",
      "review_count": 1468,
      "secondary_score": {
        "name": "Location",
        "score": 9.7
      },
      "address": "35 Robinson Road",
      "city": "Singapore",
      "country_code": "sg",
      "display_location": "Marina Bay, Singapore",
      "distance_from_center": "0.7 miles from downtown",
      "public_transport": "Telok Ayer station is within 350 yards",
      "beach_distance": "",
      "latitude": 1.279973,
      "longitude": 103.849728,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/601170671.jpg?k=efd4d5bc94d94251470451875978709dbea7da7ea6e7aa5ef5df1a7e59d8423c&o=",
      "price": {
        "total": 366.95,
        "total_formatted": "$366.95",
        "per_night": 333.59,
        "per_night_formatted": "$333.59",
        "currency": "USD",
        "original_total": 431.7,
        "original_total_formatted": "$431.70",
        "excluded_charges": 33.03,
        "excluded_charges_formatted": "$33.03",
        "hotel_currency_total": 476.85,
        "hotel_currency": "SGD",
        "discounts": [
          {
            "name": "Bonus savings",
            "amount": "$64.76"
          }
        ]
      },
      "rooms": [
        "QT King"
      ],
      "free_cancellation": true,
      "free_cancellation_until": "2026-12-27T16:00:00Z",
      "no_prepayment": false,
      "meal_plan": "",
      "availability_message": "",
      "sold_out": false,
      "badges": [
        "HFC_ROOFTOP_POOL",
        "HFC_BEACH_CHAIRS_LOUNGERS",
        "HFC_ROOMSERVICE",
        "HFC_AIRPORT_SHUTTLE"
      ],
      "preferred_partner": true,
      "sponsored": false
    },
    {
      "position": 25,
      "hotel_id": "571241",
      "name": "Holiday Inn Express Singapore Orchard Road by IHG",
      "url": "https://www.booking.com/hotel/sg/holiday-inn-express-singapore-orchard-road.html",
      "property_type_id": 204,
      "star_rating": 4,
      "review_score": 8.4,
      "review_score_word": "Very Good",
      "review_count": 1570,
      "secondary_score": {
        "name": "Location",
        "score": 9.5
      },
      "address": "20 Bideford Road",
      "city": "Singapore",
      "country_code": "sg",
      "display_location": "Orchard, Singapore",
      "distance_from_center": "1.4 miles from downtown",
      "public_transport": "Somerset station is within 450 yards",
      "beach_distance": "",
      "latitude": 1.3034465008724745,
      "longitude": 103.83671700954437,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/632017226.jpg?k=198413e3bebc81558f61ade54c8c7be2873a6fd63bad5a73a6aeec27999ea87d&o=",
      "price": {
        "total": 183.86,
        "total_formatted": "$183.86",
        "per_night": 167.14,
        "per_night_formatted": "$167.14",
        "currency": "USD",
        "original_total": null,
        "original_total_formatted": "",
        "excluded_charges": 16.55,
        "excluded_charges_formatted": "$16.55",
        "hotel_currency_total": 238.92,
        "hotel_currency": "SGD",
        "discounts": []
      },
      "rooms": [
        "Standard Queen Room - Free Breakfast"
      ],
      "free_cancellation": false,
      "free_cancellation_until": null,
      "no_prepayment": false,
      "meal_plan": "Breakfast included",
      "availability_message": "We have 6 left at this price",
      "sold_out": false,
      "badges": [
        "HFC_LUGGAGE_STORAGE",
        "HFC_GARDEN",
        "HFC_TWENTY_FOUR_HOUR_FRONT_DESK"
      ],
      "preferred_partner": true,
      "sponsored": false
    }
  ],
  "time_taken": 11.08,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Booking.com Hotel Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/booking/hotels/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Singapore"}'
```

## Related APIs

- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
