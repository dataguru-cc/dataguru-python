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
| `children` | integer | no | Number of children (0-10), e.g. 2. Give each child's age in children_ages. |
| `children_ages` | string | no | Age of each child from 0 to 17, comma-separated (e.g. 6,10). One age per child; prices are for this party. |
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
    "query": "Paris",
    "checkin": "2027-01-15",
    "checkout": "2027-01-17",
    "nights": 2,
    "adults": 2,
    "children": 2,
    "children_ages": [
      6,
      10
    ],
    "rooms": 1,
    "currency": "EUR",
    "location": "US",
    "limit": 25,
    "url": "https://www.booking.com/searchresults.html?ss=Paris&checkin=2027-01-15&checkout=2027-01-17&group_adults=2&no_rooms=1&group_children=2&age=6&age=10&lang=en-us&selected_currency=EUR"
  },
  "destination": {
    "name": "Paris",
    "breadcrumbs": [
      "France",
      "Ile de France",
      "Paris"
    ],
    "dest_id": "-1456928",
    "dest_type": "CITY"
  },
  "heading": "Paris: 3,479 properties found",
  "total_results": 3479,
  "returned_results": 25,
  "properties": [
    {
      "position": 1,
      "hotel_id": "8473698",
      "name": "Ibis Paris Gare Montparnasse Catalogne",
      "url": "https://www.booking.com/hotel/fr/ibis-paris-gare-montparnasse-catalogne.html",
      "property_type_id": 204,
      "star_rating": 3,
      "review_score": 8.6,
      "review_score_word": "Excellent",
      "review_count": 5358,
      "secondary_score": null,
      "address": "11 Rue Du Texel",
      "city": "Paris",
      "country_code": "fr",
      "display_location": "14th arr., Paris",
      "distance_from_center": "2.1 miles from downtown",
      "public_transport": "Pernety station is within 400 yards",
      "beach_distance": "",
      "latitude": 48.8368205,
      "longitude": 2.3178964,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/947714093.jpg?k=43a6da5bbfc78cdc7903a696bd546396ebc3e77c986e9a75e94558da9edab4ef&o=",
      "price": {
        "total": 779.55,
        "total_formatted": "€ 779.55",
        "per_night": 389.77,
        "per_night_formatted": "€ 389.77",
        "currency": "EUR",
        "original_total": null,
        "original_total_formatted": "",
        "excluded_charges": 22.12,
        "excluded_charges_formatted": "€ 22.12",
        "hotel_currency_total": null,
        "hotel_currency": "",
        "discounts": []
      },
      "rooms": [
        "Standard Family Suite with Two Connecting Rooms"
      ],
      "free_cancellation": true,
      "free_cancellation_until": "2027-01-14T23:00:00Z",
      "no_prepayment": true,
      "meal_plan": "Breakfast included",
      "availability_message": "",
      "sold_out": false,
      "badges": [],
      "preferred_partner": true,
      "sponsored": false
    },
    {
      "position": 24,
      "hotel_id": "488614",
      "name": "Hôtel Océanic - Grands Magasins",
      "url": "https://www.booking.com/hotel/fr/ha-tel-oca-c-anic.html",
      "property_type_id": 204,
      "star_rating": 3,
      "review_score": 8.7,
      "review_score_word": "Excellent",
      "review_count": 1405,
      "secondary_score": {
        "name": "Location",
        "score": 9.5
      },
      "address": "17 rue de la Pépinière",
      "city": "Paris",
      "country_code": "fr",
      "display_location": "8th arr., Paris",
      "distance_from_center": "1.8 miles from downtown",
      "public_transport": "Saint-Augustin station is within 200 yards",
      "beach_distance": "",
      "latitude": 48.875037124415954,
      "longitude": 2.3223651945590973,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/776427373.jpg?k=fb8f3fdbbbbd65de37330f67106a027fda3b4c962d6a6ece6c924fda4419b060&o=",
      "price": {
        "total": 483.73,
        "total_formatted": "€ 483.73",
        "per_night": 241.87,
        "per_night_formatted": "€ 241.87",
        "currency": "EUR",
        "original_total": 569.09,
        "original_total_formatted": "€ 569.09",
        "excluded_charges": 70.49,
        "excluded_charges_formatted": "€ 70.49",
        "hotel_currency_total": null,
        "hotel_currency": "",
        "discounts": [
          {
            "name": "Bonus savings",
            "amount": "€ 85.36"
          }
        ]
      },
      "rooms": [
        "Superior Room"
      ],
      "free_cancellation": true,
      "free_cancellation_until": "2027-01-12T23:00:00Z",
      "no_prepayment": true,
      "meal_plan": "",
      "availability_message": "",
      "sold_out": false,
      "badges": [
        "HFC_FAMILY_ROOMS",
        "HFC_AIRCONDITIONING",
        "HFC_TWENTY_FOUR_HOUR_FRONT_DESK",
        "HFC_BREAKFAST_IN_THE_ROOM"
      ],
      "preferred_partner": true,
      "sponsored": false
    },
    {
      "position": 25,
      "hotel_id": "54487",
      "name": "Hotel De Suede Saint Germain",
      "url": "https://www.booking.com/hotel/fr/de-suede-saint-germain.html",
      "property_type_id": 204,
      "star_rating": 4,
      "review_score": 8.3,
      "review_score_word": "Very Good",
      "review_count": 1453,
      "secondary_score": null,
      "address": "31 Rue Vaneau",
      "city": "Paris",
      "country_code": "fr",
      "display_location": "7th arr., Paris",
      "distance_from_center": "1.5 miles from downtown",
      "public_transport": "Saint-François-Xavier station is within 450 yards",
      "beach_distance": "",
      "latitude": 48.85256849460968,
      "longitude": 2.3191170394420624,
      "main_photo": "https://cf.bstatic.com/xdata/images/hotel/square600/171315993.jpg?k=c9a0ef91d2120ef84b4aa94fa4f165f5f5d13de679702c31741fccd1c3f00ed6&o=",
      "price": {
        "total": 650.91,
        "total_formatted": "€ 650.91",
        "per_night": 325.45,
        "per_night_formatted": "€ 325.45",
        "currency": "EUR",
        "original_total": 813.64,
        "original_total_formatted": "€ 813.64",
        "excluded_charges": 98.89,
        "excluded_charges_formatted": "€ 98.89",
        "hotel_currency_total": null,
        "hotel_currency": "",
        "discounts": [
          {
            "name": "Early 2027 Deal",
            "amount": "€ 162.73"
          }
        ]
      },
      "rooms": [
        "Quadruple Room"
      ],
      "free_cancellation": true,
      "free_cancellation_until": "2027-01-12T23:00:00Z",
      "no_prepayment": false,
      "meal_plan": "",
      "availability_message": "",
      "sold_out": false,
      "badges": [
        "HFC_FAMILY_ROOMS",
        "HFC_AIRCONDITIONING",
        "HFC_TWENTY_FOUR_HOUR_FRONT_DESK",
        "HFC_BREAKFAST_IN_THE_ROOM"
      ],
      "preferred_partner": true,
      "sponsored": false
    }
  ],
  "time_taken": 3.28,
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
