# Booking.com Hotel Details API: Python example

Get a Booking.com property from its URL, including description, address, star rating, review scores and featured reviews, facilities, house rules, photos, room types and, for given dates, the available offers with prices.

A working Python example for the DataGuru **Booking.com Hotel Details API**, a Booking.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/booking-hotel-details/
- Documentation: https://dataguru.cc/documentation/booking-hotel-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/booking/hotels/details`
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
| `adults` | integer | no | Number of adult guests (default 2). |
| `checkin` | string | no | Optional check-in date (YYYY-MM-DD) to get room offers and prices. |
| `checkout` | string | no | Optional checkout date (YYYY-MM-DD). Defaults to one night after check-in. |
| `currency` | string | no | Three-letter currency code for prices (default USD). |
| `hotel_url` | string | yes | Full Booking.com hotel URL (e.g. https://www.booking.com/hotel/sg/marina-bay-sands.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |
| `rooms` | integer | no | Number of rooms (default 1). |

## Response

Top-level fields: `hotel_id`, `name`, `url`, `property_type`, `star_rating`, `brands`, `description`, `address`, `latitude`, `longitude`, `reviews`, `popular_facilities`, `highlights`, `photos`, `house_rules`, `fine_print`, `languages_spoken`, `meals`, `hotel_currency`, `rooms`, `stay`, `offers`, `lowest_price`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "hotel_id": "280149",
  "name": "The Savoy",
  "url": "https://www.booking.com/hotel/gb/the-savoy.html",
  "property_type": "Hotel",
  "star_rating": 5,
  "brands": [
    "Fairmont Hotels & Resorts"
  ],
  "description": "Originally opened in 1889, the world-famous Savoy Hotel is located on the banks of the Thames and less than 5 minutes' walk from The British Museum and The Royal Opera House. The hotel was once visited by the likes of Sir Winston Churchill, Frank Sinatra and Katherine Hepburn. Perfectly located in heart of the exciting city of London, The Savoy is only 5 minutes’ walk from Covent Garden, the…",
  "address": {
    "full": "Strand, Westminster Borough, London, WC2R 0EU, United Kingdom",
    "short": "Strand, Westminster Borough, London",
    "city": "London",
    "postal_code": "WC2R 0EU",
    "country": "UK",
    "country_code": "gb"
  },
  "latitude": 51.510298307498935,
  "longitude": -0.12086033821105956,
  "reviews": {
    "score": 9.4,
    "score_word": "Wonderful",
    "count": 1376,
    "subscores": [
      {
        "name": "Staff",
        "key": "hotel_staff",
        "score": 9.7,
        "count": 1360
      },
      {
        "name": "Facilities",
        "key": "hotel_services",
        "score": 9.5,
        "count": 1363
      }
    ],
    "featured_reviews": [
      {
        "review_id": "5346963309",
        "guest_name": "Marius",
        "guest_country": "ZA",
        "score": 9.0,
        "title": "From the collection at the airport, the drive to the hotel, the reception and rooms are perfect",
        "positive": "Breakfast very good. Room amenities excellent. Beautiful and very clean carpets, which is normally something hotels struggle with. An amazing bath which easily fit 2 people!",
        "negative": "Absolutely nothing negative about this hotel.",
        "date": "2026-09-27",
        "traveller_type": "young couple",
        "room_type": "Luxury King Room"
      },
      {
        "review_id": "5292373875",
        "guest_name": "Cale",
        "guest_country": "US",
        "score": 10.0,
        "title": "Quite possibly the best hotel experience we have ever had",
        "positive": "The staff went out of the way to care for us. Truly exceptional service. And the facilities are amazing. We could have slept in that bed for 20 hours.",
        "negative": "Nothing—no notes!",
        "date": "2026-05-27",
        "traveller_type": "young couple",
        "room_type": "Superior Queen Room"
      }
    ]
  },
  "popular_facilities": [
    "Indoor swimming pool",
    "Internet",
    "Parking",
    "Family rooms",
    "Spa and wellness center"
  ],
  "highlights": [
    {
      "name": "Wellness",
      "details": [
        "Spa and wellness center",
        "Massage",
        "Sauna",
        "Steam room"
      ]
    },
    {
      "name": "Pet-friendly",
      "details": [
        "Pets welcome",
        "Fees may apply",
        "Pet basket",
        "Pet bowls"
      ]
    },
    {
      "name": "Accessibility",
      "details": [
        "Wheelchair accessible",
        "Lowered sink",
        "Raised toilet",
        "Toilet with grab rails"
      ]
    }
  ],
  "photos": [
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/947653820.jpg?k=a986d17426c51f554d533c2888ac68927caa63190365d0a1267f1492aa79bc0b&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253177.jpg?k=ba4e9cfd87920ca2454b3c646344fc3d6195c8917a07cbf4f29df0bab33da4eb&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253178.jpg?k=d6b23203144ab93db94188993069c9bcb6a81b59e20b407cdb44428c9792b49b&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253183.jpg?k=03d3e5cc391c9868b829984b1684754c3e95eb1083ebce5aae630c60e4f50b2a&o=",
    "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253182.jpg?k=c17621825f99f43a1698dc82ee8e55f508ef159d835348e2705a3132debc35ce&o="
  ],
  "house_rules": {
    "checkin_from": "3:00 PM",
    "checkin_until": "",
    "checkout_from": "",
    "checkout_until": "12:00 PM",
    "min_checkin_age": 18,
    "pets": "yes",
    "children_allowed": true,
    "cribs_allowed": true,
    "extra_beds_allowed": true,
    "accepted_cards": [
      "American Express",
      "Visa",
      "Euro/Mastercard",
      "Maestro",
      "No creditcards accepted, only cash"
    ]
  },
  "fine_print": [
    "Guests are required to show a photo ID and credit card upon check-in. Please note that all Special Requests are subject to availability and additional charges may apply.",
    "Please inform The Savoy of your expected arrival time in advance. You can use the Special Requests box when booking, or contact the property directly using the contact details in your confirmation.",
    "Guests under the age of 18 can only check in with a parent or official guardian."
  ],
  "languages_spoken": [
    "ar",
    "bg",
    "cs",
    "da",
    "de"
  ],
  "meals": [
    {
      "type": "breakfast",
      "price": "$57.87",
      "style": [],
      "cuisine": [
        "Continental",
        "Full English/Irish"
      ],
      "score": 9.5
    }
  ],
  "hotel_currency": "GBP",
  "rooms": [
    {
      "room_id": "28014918",
      "name": "One-Bedroom River View Suite",
      "description": "These large, one-bedroom suites offer unrivaled, panoramic views of the River Thames from both the sitting room and bedroom. Decorated in elegant Edwardian style, the suites offer a separate sitting room, large bedroom with private bathroom, entrance foyer and guest cloakroom. Retaining much of their original character, no two suites are the same. The spacious, luxurious marble bathrooms all…",
      "size_m2": 80,
      "bed_options": [
        "1 extra large double bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253213.jpg?k=65dca4771168828f3ee30744550bbe818f1bc0144ad3f8fe9c89f062456e12c2&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253136.jpg?k=8bff4d335c0e70da48dfdb0bc573610ee74074f4ad3fd038b21e50b8cc26893f&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253214.jpg?k=3bb7e69af5a923284566480a66314e01d4c0ec97463ebce1f1d5b272f8bbdd82&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253139.jpg?k=c878d50510f822fbf4e5f0aaaa63a2867fc55d97384edf28296da2e5909cf58e&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/694897688.jpg?k=e45ee1f3a91dfbd6a0947bc22b0da92e118b5a1902d095351b8bf1ef6215be57&o="
      ],
      "amenities": [
        "Safety deposit box",
        "Air conditioning",
        "Iron",
        "Ironing facilities",
        "Heating"
      ]
    },
    {
      "room_id": "28014930",
      "name": "Suite",
      "description": "This air-conditioned suite is comprised of a flat-screen TV with satellite channels, a private bathroom as well as a terrace with river views. The unit has 2 beds.",
      "size_m2": 42,
      "bed_options": [
        "2 extra large double bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253190.jpg?k=32ac99b167c6e25b5f37f2956f92d18b89fe494391e8c1845e051872319ce6be&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253188.jpg?k=fa4694a6abcc062376c4bcaf974ba059c3f16af63e7a0431c02265b6a6b91acf&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253193.jpg?k=8b3108e3a53721021490c98a32527da01ce8b279059d8a1b9ff2b0a9437f1a57&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253192.jpg?k=c1910dbad87f8e4e1fdbb0187fbdbfdead2fc0656ce9da70ef540c98dd2795fc&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253195.jpg?k=a62b05af268c30277d93c94139417386aa7e96387daa9a94d964a0d8763ac20e&o="
      ],
      "amenities": [
        "Safety deposit box",
        "Air conditioning",
        "Iron",
        "Ironing facilities",
        "Heating"
      ]
    },
    {
      "room_id": "28014931",
      "name": "Suite with River View",
      "description": "Featuring free toiletries and bathrobes, this suite includes a private bathroom with a bath, a shower and a hairdryer. The air-conditioned suite features a flat-screen TV with satellite channels, a minibar, a tea and coffee maker, a seating area as well as river views.",
      "size_m2": 45,
      "bed_options": [
        "1 extra large double bed, 1 sofa bed"
      ],
      "photos": [
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253169.jpg?k=0082b7facf4a3f4e036705f87412cbd5c796da161db84675bcd4ef46a6fa9fe5&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253170.jpg?k=5a3c592987c25fd0f10330a3fce2e54f3190be9559a00cf4e64992446c57b47a&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253165.jpg?k=c0859e3c83fb6a20806543558189cfe40bf07bd361b4a2367bcac65f02f1b33b&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/949253171.jpg?k=43efc1469d9fad649a69e37a12bf6e932ed66393701b320e07ca8545fbe87b81&o=",
        "https://cf.bstatic.com/xdata/images/hotel/max1024x768/694897688.jpg?k=e45ee1f3a91dfbd6a0947bc22b0da92e118b5a1902d095351b8bf1ef6215be57&o="
      ],
      "amenities": [
        "Safety deposit box",
        "Air conditioning",
        "Iron",
        "Ironing facilities",
        "Heating"
      ]
    }
  ],
  "time_taken": 10.31,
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
