# Booking.com Hotel Details API: Python example

Get a Booking.com property from its URL, including description, address, star rating, review scores and featured reviews, facilities, house rules, photos, room types and, for given dates, the available offers with prices.

A working Python example for the DataGuru **Booking.com Hotel Details API**, a Booking.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/booking-hotel-details/
- Documentation: https://dataguru.cc/documentation/booking-hotel-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/details`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `checkin` | string | no | Optional check-in date (YYYY-MM-DD) to get room offers and prices. |
| `checkout` | string | no | Optional checkout date (YYYY-MM-DD). Defaults to one night after check-in. |
| `children` | integer | no | Number of children (0-10), e.g. 2. Give each child's age in children_ages. |
| `children_ages` | string | no | Age of each child from 0 to 17, comma-separated (e.g. 6,10). One age per child; prices are for this party. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `hotel_url` | string | yes | Full Booking.com hotel URL (e.g. https://www.booking.com/hotel/sg/marina-bay-sands.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `rooms` | integer | no | Number of rooms (default 1). |

## Response

Top-level fields: `hotel_id`, `name`, `url`, `property_type`, `star_rating`, `brands`, `description`, `address`, `latitude`, `longitude`, `reviews`, `popular_facilities`, `highlights`, `photos`, `house_rules`, `fine_print`, `languages_spoken`, `meals`, `hotel_currency`, `rooms`, `stay`, `offers`, `lowest_price`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "hotel_id": "8473698",
  "name": "Ibis Paris Gare Montparnasse Catalogne",
  "url": "https://www.booking.com/hotel/fr/ibis-paris-gare-montparnasse-catalogne.html",
  "property_type": "Hotel",
  "star_rating": 3,
  "brands": [
    "ibis"
  ],
  "description": "Ideally set in the 14th arr. District of Paris, Ibis Paris Gare Montparnasse Catalogne is located 1.9 miles from Paris Expo – Porte de Versailles, 2.1 miles from Rodin Museum and 2.5 miles from Orsay Museum. With a bar, the 3-star hotel has air-conditioned rooms with free WiFi, each with a private bathroom. Private parking is available on site. At the hotel, rooms have a closet. The rooms include…",
  "address": {
    "full": "11 Rue Du Texel, 14th arr., 75014 Paris, France",
    "short": "11 Rue Du Texel, 14th arr., Paris",
    "city": "Paris",
    "postal_code": "75014",
    "country": "France",
    "country_code": "fr"
  },
  "latitude": 48.8368205,
  "longitude": 2.3178964,
  "reviews": {
    "score": 8.6,
    "score_word": "Excellent",
    "count": 5358,
    "subscores": [
      {
        "name": "Staff",
        "key": "hotel_staff",
        "score": 9.2,
        "count": 5279
      },
      {
        "name": "Facilities",
        "key": "hotel_services",
        "score": 8.4,
        "count": 5280
      }
    ],
    "featured_reviews": [
      {
        "review_id": "5364052869",
        "guest_name": "Maralgua",
        "guest_country": "MN",
        "score": 8.0,
        "title": "I've enjoyed my stay. It's in my recommendation list now.",
        "positive": "The room was clean and comfy, loved the breakfast. And I'd like to thank the staff always being able to help, especially Ms Mathilda and the person who worked from 5th to 6th of November.",
        "negative": "",
        "date": "2026-11-20",
        "traveller_type": "solo traveller",
        "room_type": "Standard Double Room"
      },
      {
        "review_id": "5357585116",
        "guest_name": "Saleh",
        "guest_country": "SA",
        "score": 10.0,
        "title": "Wonderful stay with amazing staff!",
        "positive": "Wonderful stay! The hotel was clean and comfortable. Special thanks to Mathilde and Chloé for their kindness, professionalism, and amazing hospitality. They made us feel truly welcome. Highly recommended!",
        "negative": "Nothing, everything was great!",
        "date": "2026-10-27",
        "traveller_type": "young couple",
        "room_type": "Superior Queen Room with Balcony"
      }
    ]
  },
  "popular_facilities": [
    "Family rooms",
    "Air conditioning",
    "Parking",
    "24-hour front desk",
    "Breakfast in the room"
  ],
  "highlights": [
    {
      "name": "Good breakfast",
      "details": [
        "Continental",
        "American"
      ]
    },
    {
      "name": "Family friendly",
      "details": [
        "Family rooms",
        "Flat-screen TV",
        "Air conditioning",
        "Board games/Puzzles"
      ]
    },
    {
      "name": "Parking",
      "details": [
        "Parking garage",
        "Electric charging",
        "Accessible"
      ]
    }
  ],
  "photos": [
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714093.jpg?k=43a6da5bbfc78cdc7903a696bd546396ebc3e77c986e9a75e94558da9edab4ef&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714100.jpg?k=faecc20986604b44d487c3aceaf4e815088c40c22620227cfa42242f711a9b4c&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714103.jpg?k=9d1ae536cb6f03a8e624139e19f8418cd63b01f0c36813838457dc86e96ba368&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714104.jpg?k=732c5cc10fa1c0dd0f5305ff102bd4d87cc69ac747fde11804fd707d2a80eb55&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714107.jpg?k=e2a1d414df34586cc8abb45f9c360da103fe0f127c1b6206e09187ad0ebe87df&o="
  ],
  "house_rules": {
    "checkin_from": "4:00 PM",
    "checkin_until": "",
    "checkout_from": "",
    "checkout_until": "12:00 PM",
    "min_checkin_age": null,
    "pets": "yes",
    "children_allowed": true,
    "cribs_allowed": false,
    "extra_beds_allowed": false,
    "accepted_cards": [
      "American Express",
      "Visa",
      "Euro/Mastercard",
      "No creditcards accepted, only cash"
    ]
  },
  "fine_print": [],
  "languages_spoken": [
    "en",
    "es",
    "fr",
    "uk"
  ],
  "meals": [
    {
      "type": "breakfast",
      "price": "€ 13.90",
      "style": [
        "Buffet",
        "Breakfast to go"
      ],
      "cuisine": [
        "Continental",
        "American"
      ],
      "score": 7.7
    }
  ],
  "hotel_currency": "EUR",
  "rooms": [
    {
      "room_id": "847369801",
      "name": "Standard Double Room",
      "description": "The double room offers air conditioning, soundproof walls, as well as a private bathroom featuring a shower and a hairdryer. The double room features a flat-screen TV, a wardrobe, a carpeted floor and heating. The unit offers 1 bed.",
      "size_m2": 15,
      "bed_options": [
        "1 double bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714100.jpg?k=faecc20986604b44d487c3aceaf4e815088c40c22620227cfa42242f711a9b4c&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714103.jpg?k=9d1ae536cb6f03a8e624139e19f8418cd63b01f0c36813838457dc86e96ba368&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714104.jpg?k=732c5cc10fa1c0dd0f5305ff102bd4d87cc69ac747fde11804fd707d2a80eb55&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714107.jpg?k=e2a1d414df34586cc8abb45f9c360da103fe0f127c1b6206e09187ad0ebe87df&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714109.jpg?k=17dfaede61e23d275967811021cb30865e1265e2fd8aa0d2d408e17ac4a7f3e9&o="
      ],
      "amenities": [
        "Air conditioning",
        "Heating",
        "Carpeted",
        "Soundproofing",
        "Clothes rack"
      ]
    },
    {
      "room_id": "847369802",
      "name": "Superior Queen Room with Balcony",
      "description": "The double room provides air conditioning, soundproof walls, as well as a private bathroom featuring a shower and a hairdryer. Boasting a balcony, this double room also features a wardrobe, heating and a flat-screen TV. The unit offers 1 bed.",
      "size_m2": 15,
      "bed_options": [
        "1 double bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714107.jpg?k=e2a1d414df34586cc8abb45f9c360da103fe0f127c1b6206e09187ad0ebe87df&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714110.jpg?k=4988cd38852ed83a46f69b83165d4337f8ca06f7143cc7323a909f35bf202aa5&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714111.jpg?k=07a21e86b71ad7de104e03697e3ca05ba717c4e6203a5f225f1f8048c66a50f8&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714116.jpg?k=a051f0aca6526c53244857dde85997db429dd1421c633dc52127b603842f2c16&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714108.jpg?k=77645e6823dfa75a49ac04aef61f9a5e193d0255de48667b270637dc8bd04401&o="
      ],
      "amenities": [
        "Air conditioning",
        "Heating",
        "Soundproofing",
        "Clothes rack",
        "Socket near the bed"
      ]
    },
    {
      "room_id": "847369804",
      "name": "Triple Room with One Double and One Sofa Bed",
      "description": "The triple room features air conditioning, soundproof walls, as well as a private bathroom boasting a shower and a hairdryer. The triple room offers a wardrobe, a sofa, a carpeted floor, heating, as well as a flat-screen TV. The unit has 2 beds.",
      "size_m2": 15,
      "bed_options": [
        "1 double bed, 1 sofa bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714103.jpg?k=9d1ae536cb6f03a8e624139e19f8418cd63b01f0c36813838457dc86e96ba368&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714120.jpg?k=50a15c18e53594880b767936760945afba4846403721b5c636f8b7b6bfc561a4&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714108.jpg?k=77645e6823dfa75a49ac04aef61f9a5e193d0255de48667b270637dc8bd04401&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714122.jpg?k=13a6826a68e82e924b81064dedd885b439505478e77d1d68b75205013bf5c4e0&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947714119.jpg?k=c4ceabf0b22fd82245dbf0cb8b7f32ce1ddcc92a2bec03b52d9ae28faec42209&o="
      ],
      "amenities": [
        "Air conditioning",
        "Heating",
        "Carpeted",
        "Soundproofing",
        "Clothes rack"
      ]
    }
  ],
  "stay": {
    "checkin": "2027-01-15",
    "checkout": "2027-01-17",
    "nights": 2,
    "sold_out": false,
    "adults": 2,
    "children": 2,
    "children_ages": [
      6,
      10
    ],
    "rooms": 1
  },
  "offers": [
    {
      "block_id": "847369803_376291928_2_1_133040906960896",
      "room_id": "847369803",
      "room_name": "Standard Family Suite with Two Connecting Rooms",
      "max_guests": 4,
      "max_adults": 2,
      "max_children": 2,
      "price": {
        "total": 779.55,
        "total_formatted": "€ 779.55",
        "currency": "EUR",
        "original_total": null,
        "original_total_formatted": "",
        "per_night": 389.77
      },
      "conditions": [
        "Guests: Max adults: 2, Max children: 2",
        "Good breakfast included",
        "Free cancellation before January 15, 2027",
        "No prepayment needed – pay at the property"
      ],
      "free_cancellation": true,
      "breakfast_included": true,
      "no_prepayment": true,
      "rooms_available": 7,
      "fits_party": true
    },
    {
      "block_id": "847369801_376291928_1_1_66520453480448",
      "room_id": "847369801",
      "room_name": "Standard Double Room",
      "max_guests": 2,
      "max_adults": 1,
      "max_children": 1,
      "price": {
        "total": 317.14,
        "total_formatted": "€ 317.14",
        "currency": "EUR",
        "original_total": 373.1,
        "original_total_formatted": "€ 373.10",
        "per_night": 158.57
      },
      "conditions": [
        "Guests: Max adults: 1, Max children: 1",
        "Good breakfast included",
        "Free cancellation before January 15, 2027",
        "No prepayment needed – pay at the property"
      ],
      "free_cancellation": true,
      "breakfast_included": true,
      "no_prepayment": true,
      "rooms_available": 7,
      "fits_party": false
    },
    {
      "block_id": "847369805_376291928_1_1_66520453480448",
      "room_id": "847369805",
      "room_name": "Standard Room with Two Single Beds",
      "max_guests": 2,
      "max_adults": 1,
      "max_children": 1,
      "price": {
        "total": 317.14,
        "total_formatted": "€ 317.14",
        "currency": "EUR",
        "original_total": 373.1,
        "original_total_formatted": "€ 373.10",
        "per_night": 158.57
      },
      "conditions": [
        "Guests: Max adults: 1, Max children: 1",
        "Good breakfast included",
        "Free cancellation before January 15, 2027",
        "No prepayment needed – pay at the property"
      ],
      "free_cancellation": true,
      "breakfast_included": true,
      "no_prepayment": true,
      "rooms_available": 7,
      "fits_party": false
    }
  ],
  "lowest_price": 779.55,
  "time_taken": 2.87,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Booking.com Hotel Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/booking/hotels/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hotel_url": "https://www.booking.com/hotel/sg/marina-bay-sands.html"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
