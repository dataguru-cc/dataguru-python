# Yelp Business & Restaurant Details API: Python example

Extract full Yelp business details including address, coordinates, phone, website, menu link, hours, categories, price range, amenities, and photos.

A working Python example for the DataGuru **Yelp Business & Restaurant Details API**, a Yelp scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/yelp-details/
- Documentation: https://dataguru.cc/documentation/yelp-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/details`
- Price: $0.0015 per successful request ($1.50 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Yelp Business Search](../../travel/yelp-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `target` | string | yes | Yelp business slug (e.g. sightglass-coffee-san-francisco-7) or full Yelp business URL |

## Response

Top-level fields: `business_id`, `business_name`, `business_slug`, `url`, `is_claimed`, `is_closed`, `is_currently_open`, `rating`, `review_count`, `price_range`, `categories`, `address`, `coordinates`, `phone`, `website`, `menu_url`, `year_established`, `about`, `hours`, `amenities`, `photos`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "business_id": "oOr6Ta5gZyDl6PyZ1cq7pg",
  "business_name": "East Village Pizza",
  "business_slug": "east-village-pizza-new-york",
  "url": "https://www.yelp.com/biz/east-village-pizza-new-york",
  "is_claimed": true,
  "is_closed": false,
  "is_currently_open": false,
  "rating": 4.1,
  "review_count": 696,
  "price_range": "$",
  "categories": [
    "Pizza"
  ],
  "address": {
    "formatted": "145 1st Ave New York, NY 10003",
    "street": "145 1st Ave",
    "city": "New York",
    "state": "NY",
    "postal_code": "10003",
    "country": "US",
    "neighborhoods": [
      "East Village"
    ]
  },
  "coordinates": {
    "latitude": 40.728184,
    "longitude": -73.985109
  },
  "phone": "+1 555-0100",
  "website": "https://www.eastvillagepizza.net",
  "menu_url": "https://www.eastvillagepizza.net/menu/",
  "year_established": "1997",
  "about": "Best pizza in Manhattan. Serving NYC since 1997 in the heart of East Village. East Village Pizza is known for classic New York slices, late-night hours, and fast delivery. Owned by Frank since 2003, with 28+ years of experience making and baking pizza in NYC. We focus on fresh ingredients, crispy crust, and authentic flavor. Whether you're looking for a quick slice, late-night pizza, or one of…",
  "hours": {
    "Mon": "11:00 AM - 4:00 AM (Next day)",
    "Tue": "11:00 AM - 4:00 AM (Next day)",
    "Wed": "11:00 AM - 4:00 AM (Next day)",
    "Thu": "11:00 AM - 11:00 PM",
    "Fri": "11:00 AM - 5:00 AM (Next day)",
    "Sat": "11:00 AM - 5:00 AM (Next day)",
    "Sun": "11:00 AM - 4:00 AM (Next day)",
    "Thu, Dec 24, 2026": "11:00 AM - 11:00 PM"
  },
  "amenities": [
    {
      "name": "Offers delivery",
      "available": true
    },
    {
      "name": "Offers take-out",
      "available": true
    },
    {
      "name": "Takes reservations",
      "available": false
    }
  ],
  "photos": [
    "https://s3-media0.fl.yelpcdn.com/businessregularlogo/rmZUhqlrJ_h5eqX0MsDGpg/ms.jpg",
    "https://s3-media0.fl.yelpcdn.com/buphoto/PGkY166aEMzcns3HhV7uaQ/s.jpg",
    "https://s3-media0.fl.yelpcdn.com/bphoto/m_q8O3vifJvbyoeTIZ2UxQ/l.jpg",
    "https://s3-media0.fl.yelpcdn.com/bphoto/gj_R5Cfrg8AXu5OCXzLyUw/l.jpg",
    "https://s3-media0.fl.yelpcdn.com/bphoto/DY4CuCKBCTsQ8i9QcMW_aQ/l.jpg"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yelp Business & Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yelp/details" \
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
