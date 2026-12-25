# OpenTable Restaurant Details API: Python example

Get an OpenTable restaurant from its URL, including cuisine, price band, detailed diner ratings, review summary, recent reviews, address and coordinates, contact details, hours, dress code, amenities, menus, experiences, popular dishes, photos, private dining and FAQs.

A working Python example for the DataGuru **OpenTable Restaurant Details API**, a OpenTable scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/opentable-restaurant-details/
- Documentation: https://dataguru.cc/documentation/opentable-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/opentable/restaurants/details`
- Price: $0.0047 per successful request ($4.70 per 1,000). New accounts get $1.00 of free credit.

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
| `restaurant_url` | string | yes | Full OpenTable restaurant URL (e.g. https://www.opentable.com/r/the-original-ivy-west-end-london). |

## Response

Top-level fields: `restaurant_id`, `name`, `url`, `permanently_closed`, `cuisine`, `cuisines`, `dining_style`, `price_band`, `price_level`, `currency_symbol`, `description`, `review_summary`, `rating`, `ratings`, `rating_distribution`, `rated_review_count`, `review_count`, `recent_bookings`, `review_tags`, `awards`, `address`, `neighborhood`, `metro`, `cross_street`, `latitude`, `longitude`, `time_zone`, `phone`, `website`, `facebook_url`, `hours`, `dress_code`, `parking`, `parking_details`, `public_transit`, `executive_chef`, `entertainment`, `catering`, `amenities`, `payment_options`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "restaurant_id": 98928,
  "name": "The Original Ivy, West End",
  "url": "https://www.opentable.com/r/the-original-ivy-west-end-london",
  "permanently_closed": false,
  "cuisine": "British",
  "cuisines": [
    "British",
    "Breakfast"
  ],
  "dining_style": "Casual Elegant",
  "price_band": "£25 and under",
  "price_level": 2,
  "currency_symbol": "£",
  "description": "The Original Ivy restaurant in the West End, Covent Garden, London, is a British institution that serves classic British dishes with a private room for hire.",
  "review_summary": "The Original Ivy in West End exudes historic charm, offering \"fantastic first class dining in a historical location.\" Guests rave about the \"beautiful atmosphere, great service, and fantastic food.\" Highlights include \"excellent service\" and \"delicious food,\" making it a \"special place\" for memorable occasions. The staff are noted for being \"attentive without being intrusive,\" ensuring a…",
  "rating": 4.4,
  "ratings": {
    "overall": 4.4,
    "food": 4.5,
    "service": 4.4,
    "ambience": 4.5,
    "value": 4.1,
    "noise": 3.0
  },
  "rating_distribution": {
    "5": 1640,
    "4": 396,
    "3": 240,
    "2": 95,
    "1": 77
  },
  "rated_review_count": 2448,
  "review_count": 7158,
  "recent_bookings": 116,
  "review_tags": [
    "Good for special occasions",
    "Charming",
    "Great for fine wines"
  ],
  "awards": [],
  "address": {
    "full": "1-5 West Street, London, WC2H 9NQ, United Kingdom",
    "line1": "1-5 West Street",
    "line2": "",
    "city": "London",
    "state": "",
    "postal_code": "WC2H 9NQ",
    "country": "United Kingdom"
  },
  "neighborhood": "Covent Garden",
  "metro": "London",
  "cross_street": "",
  "latitude": 51.512802,
  "longitude": -0.128012,
  "time_zone": "BST",
  "phone": "+1 555-0100",
  "website": "https://ivycollection.com/restaurants/the-ivy-west-street/",
  "facebook_url": "http://www.facebook.com/TheIvyWestSt/?fref=ts",
  "hours": [
    "Mon, Wed 11:30–00:00",
    "Tue, Sun 11:30–01:00",
    "Thu–Sat 09:00–01:00"
  ],
  "dress_code": "Smart Casual",
  "parking": "None",
  "parking_details": "Our nearest parking is the Q-Park, Chinatown on Newport Place. WC2H 7PU (3 minutes’ walk from the restaurant).",
  "public_transit": "The nearest tube station is Leicester Square.\nLeave by Exit 3 and turn right. Walk up Charing Cross Road and take the 2nd turning on your right into Litchfield Street. The entrance to the restaurant is around the left hand corner on West Street, opposite St Martin's Theatre.",
  "executive_chef": "Patrizio Petrucci",
  "entertainment": "",
  "catering": "",
  "amenities": [
    "Banquet",
    "Bar/Lounge",
    "Beer",
    "Cocktails",
    "Counter Seating"
  ],
  "payment_options": [
    "AMEX",
    "Mastercard",
    "Visa"
  ],
  "outdoor_seating": false,
  "bar_seating": false,
  "max_party_size": 8,
  "booking_window_days": 90,
  "takeout": false,
  "order_online_url": "",
  "delivery_partners": [],
  "private_dining": {
    "available": true,
    "description": "Established in the heart of Theatre Land in London’s Covent Garden, The Ivy’s restaurant and private dining room are the epitome of glamour with iconic shimmering Central Dining Bar, signature harlequin stained-glass windows, oak panelling and striking contemporary art collection.",
    "phone": "+1 555-0100",
    "largest_capacity": 100,
    "rooms": [
      {
        "name": "The Private Room",
        "description": "The Private Room is a private-dining jewel in The Ivy’s crown. It boasts a stunning bespoke bar and an incredible collection of contemporary art that sits alongside the signature harlequin stained-glass windows and oak panelling. It creates an irresistibly elegant and alluring space, full of possibility. Whether a book launch, landmark celebration or cocktail party, The Private Room accommodates…",
        "max_capacity": null
      }
    ]
  },
  "profile_photo": "https://resizer.otstatic.com/v4/photos/98912493-1?width=640&height=640",
  "photos": [
    {
      "url": "https://resizer.otstatic.com/v3/photos/98912493-1",
      "category": "other",
      "source": "Yext",
      "width": 2005,
      "height": 1337
    },
    {
      "url": "https://resizer.otstatic.com/v3/photos/53579255-2",
      "category": "interior",
      "source": "Restaurant",
      "width": 4928,
      "height": 3280
    },
    {
      "url": "https://resizer.otstatic.com/v3/photos/94757694-2",
      "category": "interior",
      "source": "Restaurant",
      "width": 3600,
      "height": 2400
    }
  ],
  "photo_count": 2024,
  "popular_dishes": [
    {
      "name": "Steak tartare",
      "description": "Egg yolk capers cornichons shallots and toasted sourdough or gluten free toast",
      "review_count": 10,
      "photo": "https://resizer.otstatic.com/v4/photos/90032718-1?width=320&height=320"
    },
    {
      "name": "Beef Wellington (for two)",
      "description": "truffled mash green beans and red wine sauce (Cooking time 45 minutes)",
      "review_count": 9,
      "photo": "https://resizer.otstatic.com/v4/photos/91470146-1?width=320&height=320"
    },
    {
      "name": "Minute Steak",
      "description": "Thinly-beaten steak with peppercorn sauce onions thick cut chips and watercress (495 supplement)",
      "review_count": 6,
      "photo": ""
    }
  ],
  "experiences": [
    {
      "experience_id": 774693,
      "name": "New Year's Eve Set Dinner Menu",
      "type": "Set menu",
      "description": "£120 for a three-course menu, with Champagne on arrival. Ring in the New Year at The Ivy and make this New Year's Eve one to remember - soak up the glamour as the countdown to midnight builds, surrounded by the people who matter most.\nThis is more than a celebration. It's an evening of taste, tradition, and timeless style, wrapped in the sparkle only New Year's Eve can bring. A deposit of £20 per…",
      "price_from": 20.0,
      "currency": "GBP",
      "price_type": "per person",
      "start_date": "2026-12-31",
      "end_date": "2026-12-31",
      "bookable": true,
      "sold_out": false
    },
    {
      "experience_id": 799473,
      "name": "Festive Set Menu",
      "type": "Set menu",
      "description": "Celebrate the magic of Christmas with our Festive Set Menu. Join us at The Original Ivy for a deliciously festive occasion, perfect for creating new holiday traditions. Our beautifully curated Set Menu is available at £65 for two-courses and £75 for three-courses and includes an Ivy Christmas Cracker, a side, tea or coffee. The Festive set menu features seasonal favourites, indulgent treats, and…",
      "price_from": 65.0,
      "currency": "GBP",
      "price_type": "per person",
      "start_date": "2026-11-04",
      "end_date": "2026-12-29",
      "bookable": true,
      "sold_out": false
    },
    {
      "experience_id": 834979,
      "name": "Festive Group Menu",
      "type": "Set menu",
      "description": "£65 for two courses, £75 for three courses.\nCelebrate the magic of Christmas with our beautifully curated Festive Set Menu, complete with The Ivy Christmas cracker, a side, and tea or coffee — perfect for creating new holiday traditions.\nJoin us at The Ivy for a deliciously festive occasion, where the Festive Set Menu features seasonal favourites, indulgent treats, and a touch of The Ivy sparkle…",
      "price_from": 10.0,
      "currency": "GBP",
      "price_type": "per person",
      "start_date": "2026-11-04",
      "end_date": "2026-12-29",
      "bookable": true,
      "sold_out": false
    }
  ],
  "menus": [
    {
      "title": "Festive A La Carte",
      "currency": "GBP",
      "sections": [
        {
          "title": "Starters",
          "description": "",
          "items": [
            {
              "name": "Butternut squash soup",
              "description": "roasted chestnuts, wild mushrooms, mascarpone and Greek cress",
              "price": 10.5
            },
            {
              "name": "Tempura nobashi prawns",
              "description": "wasabi mayonnaise, charred lime, citrus-pickled mooli and coriander cress",
              "price": 15.95
            }
          ]
        },
        {
          "title": "Mains",
          "description": "",
          "items": [
            {
              "name": "Miso aubergine",
              "description": "red pepper tapenade, rose harissa couscous and coconut yoghurt",
              "price": 24.25
            },
            {
              "name": "Truffle-stuffed chicken breast",
              "description": "wild mushrooms, celeriac purée, watercress and chicken jus",
              "price": 22.95
            }
          ]
        }
      ]
    },
    {
      "title": "Festive Set Menu",
      "currency": "GBP",
      "sections": [
        {
          "title": "Festive Set Menu",
          "description": "",
          "items": [
            {
              "name": "Truffle arancini",
              "description": "Fried Arborio rice balls with truffle cheese",
              "price": 8.75
            },
            {
              "name": "Caviar and crisps",
              "description": "Imperial caviar, golden potatoes, sour cream, Parmesan and chives",
              "price": 27.5
            }
          ]
        },
        {
          "title": "Sides",
          "description": "Please choose one of the following sides:",
          "items": [
            {
              "name": "Brussels sprouts",
              "description": "Chestnuts and cranberries",
              "price": null
            },
            {
              "name": "Pigs in blankets",
              "description": "",
              "price": 6.95
            }
          ]
        }
      ]
    }
  ],
  "reviews": [
    {
      "review_id": "OT-98928-2110432571-370062267077",
      "text": "Ideal for a special dinner before seeing a show or for a special occasion, price for everyday dining",
      "rating": 4.0,
      "food": 4.0,
      "service": 4.0,
      "ambience": 4.0,
      "value": 3.0,
      "noise": "Energetic",
      "author": "Joanne",
      "author_metro": "Buckinghamshire",
      "author_review_count": 0,
      "submitted_at": "2026-12-15T12:09:13Z",
      "dined_at": "2026-12-14T17:30:00+00:00",
      "helpful_votes": 0,
      "restaurant_reply": "",
      "photos": []
    },
    {
      "review_id": "OT-98928-2110435263-310103881051",
      "text": "We had a very enjoyable evening. Ages in our party ranged from 12 to 84 years.",
      "rating": 5.0,
      "food": 5.0,
      "service": 5.0,
      "ambience": 5.0,
      "value": 4.0,
      "noise": "Moderate",
      "author": "Mark",
      "author_metro": "London",
      "author_review_count": 1,
      "submitted_at": "2026-12-14T19:53:59Z",
      "dined_at": "2026-12-13T18:00:00+00:00",
      "helpful_votes": 0,
      "restaurant_reply": "",
      "photos": []
    },
    {
      "review_id": "OT-98928-2110436238-340057471774",
      "text": "Lovely experience and festive pudding and cocktail lovely",
      "rating": 5.0,
      "food": 5.0,
      "service": 5.0,
      "ambience": 5.0,
      "value": 5.0,
      "noise": "Moderate",
      "author": "Natalie",
      "author_metro": "London",
      "author_review_count": 1,
      "submitted_at": "2026-12-14T12:37:03Z",
      "dined_at": "2026-12-13T17:00:00+00:00",
      "helpful_votes": 0,
      "restaurant_reply": "",
      "photos": [
        "https://resizer.otstatic.com/v4/photos/99603560-1?width=752&height=752",
        "https://resizer.otstatic.com/v4/photos/99603559-1?width=752&height=752"
      ]
    }
  ],
  "faqs": [
    {
      "question": "What is this restaurant's stand-out or favorite dish?",
      "answer": "The shepherd’s pie is a recurring favourite, several guests praise it and it appears on the menu as the Festive shepherd’s pie."
    },
    {
      "question": "Does this restaurant serve alcohol?",
      "answer": "Yes, The Original Ivy serves alcohol: the menu lists cocktails (for example the Bear Paloma £12.95) and sparkling wine by the glass (Laurent‑Perrier La Cuvée £18.50), and guests praise its cocktails and wine list."
    },
    {
      "question": "Does this restaurant have outdoor seating?",
      "answer": "Yes, guests have dined on the attractive front patio, enjoying warm-weather meals there."
    }
  ],
  "featured_in": [
    {
      "title": "Restaurant review: The Original Ivy, West End",
      "url": "https://www.thelondoneconomic.com/food-drink/restaurant-review-the-original-ivy-west-end-400860",
      "summary": "The review praises the restaurant’s lively, elegant dining room, attentive service and classic dishes, including crispy duck salad, shepherd’s pie and Rhum Au Baba. Despite slow dessert service, the reviewer says it is a must-visit and felt very well looked after."
    }
  ],
  "time_taken": 5.99,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenTable Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opentable/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.opentable.com/r/the-original-ivy-west-end-london"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
