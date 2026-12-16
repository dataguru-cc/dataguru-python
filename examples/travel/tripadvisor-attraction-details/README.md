# TripAdvisor Attraction Details API: Python example

Get a TripAdvisor attraction from its URL, including rating, review count, ranking, awards, description, address and coordinates, contact details, opening hours, suggested duration, recent reviews, tickets and tours, and nearby places.

A working Python example for the DataGuru **TripAdvisor Attraction Details API**, a TripAdvisor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tripadvisor-attraction-details/
- Documentation: https://dataguru.cc/documentation/tripadvisor-attraction-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tripadvisor/attractions/details`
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
| `attraction_url` | string | yes | Full TripAdvisor attraction URL (e.g. https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html). |
| `location` | string | no | Two-letter country code to fetch the page from (default US). |

## Response

Top-level fields: `location_id`, `geo_id`, `name`, `url`, `rating`, `review_count`, `ranking`, `ranking_position`, `award`, `description`, `address`, `neighborhood`, `neighborhood_description`, `latitude`, `longitude`, `phone`, `website`, `opening_hours`, `opening_hours_summary`, `open_now`, `duration`, `breadcrumbs`, `images`, `photo_count`, `reviews`, `tickets_and_tours`, `nearby`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location_id": "2149128",
  "geo_id": "294265",
  "name": "Gardens by the Bay",
  "url": "https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html",
  "rating": 4.7,
  "review_count": 62650,
  "ranking": "#2 of 1,340 things to do in Singapore",
  "ranking_position": 2,
  "award": "Travelers’ Choice Best of the Best 2026",
  "description": "An integral part of Singapore's \"City in a Garden\" vision, Gardens by the Bay spans a total of 101 hectares of prime land at the heart of Singapore's new downtown - Marina Bay. Comprising three waterfront gardens - Bay South, Bay East and Bay Central - Gardens by the Bay will be a showcase of horticulture and garden artistry that will bring the world of plants to Singapore and present Singapore…",
  "address": {
    "full": "18 Marina Gardens Drive Supertree Grove, Singapore 018953 Singapore",
    "street": "18 Marina Gardens Drive Supertree Grove",
    "postal_code": "018953",
    "country": "SG"
  },
  "neighborhood": "Central Area/City Area",
  "neighborhood_description": "Singapore's Central Area, also known as the City Area, is a treasure trove of cultural, historical, and modern attractions. Uncover the rich history of this neighborhood at the National Museum of Singapore or the Asian Civilisations Museum. Marvel at iconic landmarks such as the Marina Bay Sands and the towering skyscrapers that punctuate the skyline. The Central Area is a food lover's paradise…",
  "latitude": 1.281566,
  "longitude": 103.86361,
  "phone": "+1 555-0100",
  "website": "http://www.gardensbythebay.com.sg",
  "opening_hours": [
    {
      "day": "Monday",
      "hours": [
        "5:00 AM - 2:00 AM"
      ]
    },
    {
      "day": "Tuesday",
      "hours": [
        "5:00 AM - 2:00 AM"
      ]
    },
    {
      "day": "Wednesday",
      "hours": [
        "5:00 AM - 2:00 AM"
      ]
    }
  ],
  "opening_hours_summary": "Mo-Su 05:00-02:00",
  "open_now": null,
  "duration": "More than 3 hours",
  "breadcrumbs": [
    {
      "name": "Asia",
      "url": "https://www.tripadvisor.com/Tourism-g2-Asia-Vacations.html"
    },
    {
      "name": "Singapore",
      "url": "https://www.tripadvisor.com/Tourism-g294262-Singapore-Vacations.html"
    },
    {
      "name": "Singapore",
      "url": "https://www.tripadvisor.com/Tourism-g294265-Singapore-Vacations.html"
    }
  ],
  "images": [
    "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/05/d9/0e/f0/gardens-by-the-bay.jpg?w=1200&h=-1&s=1"
  ],
  "photo_count": 67286,
  "reviews": [
    {
      "review_id": "1088840467",
      "title": "What a beautiful place",
      "text": "This is one of the most remarkable places I have been to in years. Take a tour around the cloud forest and experience dinosaurs from the Lost World… breathtaking.\nThen go around the flower garden with Disney displays.\nThe sky walk is sensational, although a little scary for anyone not too good with heights.\nFinally go around the flower dome, currently with lots of Christmas bits in and around the…",
      "rating": 5.0,
      "author": "CoolDad66",
      "author_location": "Bury St. Edmunds, United Kingdom",
      "author_contributions": 81,
      "visit_date": "Dec 2026",
      "trip_type": "Couples",
      "written_date": "December 14, 2026",
      "helpful_votes": 0,
      "url": "https://www.tripadvisor.com/ShowUserReviews-g294265-d2149128-r1088840467-Gardens_by_the_Bay-Singapore.html"
    },
    {
      "review_id": "1088787999",
      "title": "Enthralling domes and peaceful gardens.",
      "text": "We’ve been here twice before and it never ceases to amaze. The closer you look the more you discover. There is a huge range of plants in the 2 domes and the remarkable thing is that they all seem to be in immaculate condition. Not a weed in sight either! The various sculptures and themed additions are brilliantly done and seem to blend into the plants so seamlessly. The outside gardens are also a…",
      "rating": 5.0,
      "author": "RoverP",
      "author_location": "Inverness, United Kingdom",
      "author_contributions": 891,
      "visit_date": "Dec 2026",
      "trip_type": "Couples",
      "written_date": "December 14, 2026",
      "helpful_votes": 0,
      "url": "https://www.tripadvisor.com/ShowUserReviews-g294265-d2149128-r1088787999-Gardens_by_the_Bay-Singapore.html"
    },
    {
      "review_id": "1088761743",
      "title": "It's ok",
      "text": "It was an experience bellow the expectations. To crowded. The domes are super expensive and not that inetesting.",
      "rating": 3.0,
      "author": "ppa10",
      "author_location": "Lisbon, Portugal",
      "author_contributions": 3532,
      "visit_date": "Dec 2026",
      "trip_type": "Solo",
      "written_date": "December 14, 2026",
      "helpful_votes": 0,
      "url": "https://www.tripadvisor.com/ShowUserReviews-g294265-d2149128-r1088761743-Gardens_by_the_Bay-Singapore.html"
    }
  ],
  "tickets_and_tours": [
    {
      "title": "Singapore Guided Tour with 2 Light Shows & 40 minute River Cruise",
      "url": "https://www.tripadvisor.com/AttractionProductReview-g294265-d33010182-Singapore_Guided_Tour_with_2_Light_Shows_40_minute_River_Cruise-Singapore.html",
      "price_from": 34.0,
      "original_price": 36.0,
      "currency": "USD",
      "duration": "4h",
      "info": "Private and Luxury",
      "review_count": 19,
      "free_cancellation": true,
      "labels": [
        "5",
        "% off"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/35/2f/af/73/caption.jpg?w=800&h=800&s=1"
    },
    {
      "title": "Private Tour Singapore Nighttime sightseeing + River Cruise",
      "url": "https://www.tripadvisor.com/AttractionProductReview-g294265-d27785364-Private_Tour_Singapore_Nighttime_sightseeing_River_Cruise-Singapore.html",
      "price_from": 163.0,
      "original_price": 181.0,
      "currency": "USD",
      "duration": "3h 30m",
      "info": "Private and Luxury",
      "review_count": 56,
      "free_cancellation": true,
      "labels": [
        "10",
        "% off"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2f/fe/b4/23/caption.jpg?w=800&h=800&s=1"
    },
    {
      "title": "Light to night guided tour: Water B River Cruise & 02 Light Shows",
      "url": "https://www.tripadvisor.com/AttractionProductReview-g294265-d32999558-Light_to_night_guided_tour_Water_B_River_Cruise_02_Light_Shows-Singapore.html",
      "price_from": 32.0,
      "original_price": 36.0,
      "currency": "USD",
      "duration": "4h",
      "info": "Private and Luxury",
      "review_count": 27,
      "free_cancellation": true,
      "labels": [
        "10",
        "% off"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/35/2f/4e/2c/caption.jpg?w=800&h=800&s=1"
    }
  ],
  "nearby": [
    {
      "type": "restaurant",
      "name": "Hopscotch (gardens By The Bay)",
      "url": "https://www.tripadvisor.com/Restaurant_Review-g294265-d25152754-Reviews-Hopscotch_gardens_By_The_Bay-Singapore.html",
      "rating": 4.7,
      "review_count": 184,
      "distance": "322 ft",
      "categories": [
        "$$ - $$$",
        "Bar",
        "Fusion",
        "Vegan options"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2f/45/8b/98/hopscotch-gardens-by.jpg?w=200&h=-1&s=1"
    },
    {
      "type": "restaurant",
      "name": "Spago Dining Room by Wolfgang Puck",
      "url": "https://www.tripadvisor.com/Restaurant_Review-g294265-d8683187-Reviews-Spago_Dining_Room_by_Wolfgang_Puck-Singapore.html",
      "rating": 4.7,
      "review_count": 2625,
      "distance": "0.2 mi",
      "categories": [
        "$$$$",
        "American",
        "Bar",
        "Vegetarian friendly"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2e/07/7e/29/big-eye-tuna-tartare.jpg?w=100&h=-1&s=1"
    },
    {
      "type": "restaurant",
      "name": "Spago Bar & Lounge",
      "url": "https://www.tripadvisor.com/Restaurant_Review-g294265-d13110781-Reviews-Spago_Bar_Lounge-Singapore.html",
      "rating": 4.8,
      "review_count": 2962,
      "distance": "0.2 mi",
      "categories": [
        "$$ - $$$",
        "Bar",
        "International",
        "Vegetarian friendly"
      ],
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/34/e2/f2/da/every-hour-is-social.jpg?w=200&h=-1&s=1"
    }
  ],
  "time_taken": 2.73,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TripAdvisor Attraction Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tripadvisor/attractions/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"attraction_url": "https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
