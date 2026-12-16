# OpenTable Restaurant Search API: Python example

Search OpenTable restaurants by cuisine, name or keyword in a city and get matching restaurants with cuisine, price band, diner ratings, review counts, neighborhood, address, coordinates, phone, photos and takeout options.

A working Python example for the DataGuru **OpenTable Restaurant Search API**, a OpenTable scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/opentable-restaurant-search/
- Documentation: https://dataguru.cc/documentation/opentable-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/opentable/restaurants/search`
- Price: $0.02 per successful request ($20.00 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of restaurants to return (1-100). Default: `50`. |
| `query` | string | yes | What to search for, including the city, e.g. "italian new york", "steakhouse chicago" or "London". |

## Response

Top-level fields: `query`, `keywords`, `metro_id`, `search_latitude`, `search_longitude`, `total_results`, `count`, `search_url`, `restaurants`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "sushi san francisco",
  "keywords": "sushi",
  "metro_id": 4,
  "search_latitude": 37.7829745,
  "search_longitude": -122.4182459,
  "total_results": 86,
  "count": 50,
  "search_url": "https://www.opentable.com/s?term=sushi+san+francisco",
  "restaurants": [
    {
      "restaurant_id": 108919,
      "name": "Roka Akor - San Francisco",
      "url": "https://www.opentable.com/r/roka-akor-san-francisco",
      "cuisine": "Steakhouse",
      "dining_style": "Casual Elegant",
      "price_band": "$50 and over",
      "price_level": 4,
      "currency_symbol": "$",
      "rating": 4.7,
      "review_count": 2549,
      "recent_bookings": 71,
      "neighborhood": "Financial District / Embarcadero",
      "address": {
        "full": "801 Montgomery Street, San Francisco, CA 94133",
        "line1": "801 Montgomery Street",
        "line2": "",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "94133",
        "country": ""
      },
      "latitude": 37.7965511,
      "longitude": -122.4038752,
      "phone": "+1 555-0100",
      "description": "Roka Akor is a premier steakhouse serving the finest steak, seafood, and sushi. Renowned for our exquisite Japanese Wagyu and Certified Kobe Beef, we are part of an elite group of fewer than 40 restaurants in the U.S. licensed to serve this coveted delicacy. All of our meats and vegetables are expertly grilled to perfection over an Open Flame Charcoal Robata Grill. Elevate your dining experience…",
      "review_highlight": "The Omakase experience for two was excellent. all of the preparations were elegant.",
      "photos": [
        "https://resizer.otstatic.com/v4/photos/67409004-3?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69245138-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69245146-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69245151-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69245143-2?width=640&height=360"
      ],
      "outdoor_seating": true,
      "bar_seating": true,
      "max_party_size": 8,
      "private_dining": true,
      "takeout": true,
      "order_online_url": "https://www.doordash.com/store/roka-akor-san-francisco-3307/",
      "delivery_partners": [
        {
          "name": "Uber Eats",
          "url": "https://ubertrk.com/c/2606859/811249/5714?prodsku=68b4763e-e2e3-40e3-beee-7477dfab1831&u=https%3A%2F%2Fwww.ubereats.com%2Fstore%2Froka-akor-san-francisco%2FaLR2PuLjQOO-7nR336sYMQ%3Futm_campaign%3DCM2087649-affiliates-impactradius_1_-99_US-National_e_all_acq_cpa_en-us_%7Birmpname%7D_click-%7Bclickid%7D&intsrc=CATF_5854"
        }
      ],
      "awards": [],
      "offers": [],
      "just_added": false,
      "position": 3
    },
    {
      "restaurant_id": 212743,
      "name": "Okane",
      "url": "https://www.opentable.com/okane",
      "cuisine": "Japanese",
      "dining_style": "Casual Dining",
      "price_band": "$30 and under",
      "price_level": 2,
      "currency_symbol": "$",
      "rating": 4.6,
      "review_count": 565,
      "recent_bookings": 15,
      "neighborhood": "SOMA",
      "address": {
        "full": "669 Townsend Street, San Francisco, CA 94103",
        "line1": "669 Townsend Street",
        "line2": "",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "94103",
        "country": ""
      },
      "latitude": 37.770498,
      "longitude": -122.4029764,
      "phone": "+1 555-0100",
      "description": "Okane specializes in izakaya and sushi, providing the Bay Area with an engaging new dining and drinking option that affords guests one of the City’s most authentic Japanese izakaya experiences with an emphasis on traditional dishes.",
      "review_highlight": "The same fantastic atmosphere and excellent food quality I have come to expect with exceptional service that never ceases to rise to new levels. ￼",
      "photos": [
        "https://resizer.otstatic.com/v4/photos/69516734-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/26434411-5?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69516763-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69516762-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/52971821-2?width=640&height=360"
      ],
      "outdoor_seating": false,
      "bar_seating": false,
      "max_party_size": 8,
      "private_dining": false,
      "takeout": false,
      "order_online_url": "",
      "delivery_partners": [],
      "awards": [
        "MICHELIN",
        "MICHELIN"
      ],
      "offers": [],
      "just_added": false,
      "position": 24
    },
    {
      "restaurant_id": 212161,
      "name": "Hana Japan Steak & Seafood - Berkeley",
      "url": "https://www.opentable.com/hana-japan-steak-seafood-berkeley",
      "cuisine": "Japanese (Hibachi)",
      "dining_style": "Casual Dining",
      "price_band": "$31 to $50",
      "price_level": 3,
      "currency_symbol": "$",
      "rating": 4.5,
      "review_count": 535,
      "recent_bookings": 12,
      "neighborhood": "Berkeley",
      "address": {
        "full": "235 University Avenue, Berkeley Marina, Berkeley, CA 94710",
        "line1": "235 University Avenue",
        "line2": "Berkeley Marina",
        "city": "Berkeley",
        "state": "CA",
        "postal_code": "94710",
        "country": ""
      },
      "latitude": 37.864191,
      "longitude": -122.3133484,
      "phone": "+1 555-0100",
      "description": "A local family-owned favorite since 1978, Hana Japan Steak & Seafood in Berkeley brings together fire, flavor, and a chef-led hibachi experience that makes dinner feel like a celebration. Every reservation is for our interactive teppanyaki tables, where skilled chefs cook steak, seafood, chicken, and vegetables in front of you with showmanship and crowd-favorite moments like the onion…",
      "review_highlight": "It was a great Birthday experience and shout out to the chef he was amazing",
      "photos": [
        "https://resizer.otstatic.com/v4/photos/62515928-4?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/26595815-3?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69136492-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/52961897-2?width=640&height=360",
        "https://resizer.otstatic.com/v4/photos/69136523-2?width=640&height=360"
      ],
      "outdoor_seating": false,
      "bar_seating": true,
      "max_party_size": 24,
      "private_dining": false,
      "takeout": true,
      "order_online_url": "https://order.toasttab.com/online/hana-japan-berkeley-235-university-avenue",
      "delivery_partners": [
        {
          "name": "Uber Eats",
          "url": "https://ubertrk.com/c/2606859/811249/5714?prodsku=5ce26891-dbf7-47db-8d24-2b04a2a0b128&u=https%3A%2F%2Fwww.ubereats.com%2Fsan-francisco%2Ffood-delivery%2Fhana-japan-steak-%2526-seafood%2FXOJokdv3R9uNJCsEoqCxKA%2F%3Futm_campaign%3Daffiliate-ir-%7Birmpname%7D_1_-99_national_e_all_acq_cpa_en_click-%7Bclickid%7D&intsrc=CATF_5854"
        }
      ],
      "awards": [],
      "offers": [],
      "just_added": false,
      "position": 45
    }
  ],
  "time_taken": 8.45,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "OpenTable Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/opentable/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "italian new york"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
