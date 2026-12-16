# Airbnb Search API: Python example

Search homes and vacation rentals on Airbnb by location, dates, and guests.

A working Python example for the DataGuru **Airbnb Search API**, a Airbnb scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/airbnb-search/
- Documentation: https://dataguru.cc/documentation/airbnb-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/search`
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
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `page` | integer | no | Results page number Default: `1`. |
| `query` | string | yes | City, state, or address to search, e.g. Orlando, FL |

## Response

Top-level fields: `query`, `url`, `page`, `check_in`, `check_out`, `total_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "Orlando, FL",
  "url": "https://www.airbnb.com/s/Orlando--FL/homes?room_types%5B%5D=Entire+home%2Fapt&checkin=2027-01-15&checkout=2027-01-18",
  "page": 1,
  "check_in": "2027-01-15",
  "check_out": "2027-01-18",
  "total_results": 18,
  "results": [
    {
      "listing_id": "4806365",
      "url": "https://www.airbnb.com/rooms/4806365",
      "title": "Condo in Kissimmee",
      "subtitle": "Resort villa with a jacuzzi, pools, a water park, and a fully equipped kitchen",
      "rating": 4.87,
      "reviews_count": 613,
      "display_price": "$256 for 3 nights, originally $360",
      "discounted_price": "$256",
      "original_price": "$360",
      "price_qualifier": "for 3 nights",
      "latitude": 28.32996,
      "longitude": -81.59747,
      "badges": [
        "Guest favorite"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/1c92a0e1-ef4f-439d-8d66-e25d6eacdc7f.jpg",
        "https://a0.muscache.com/im/pictures/c055dbc3-4d97-4fb5-9b0a-c3750226a37d.jpg",
        "https://a0.muscache.com/im/pictures/ad8b4a00-caf9-4a15-af0b-311b9e6fb280.jpg",
        "https://a0.muscache.com/im/pictures/4b8e44ed-22c1-436c-a291-513978d9f062.jpg",
        "https://a0.muscache.com/im/pictures/b038c05b-3003-4047-81e4-c21c2f35bfbf.jpg"
      ]
    },
    {
      "listing_id": "963623512870881244",
      "url": "https://www.airbnb.com/rooms/963623512870881244",
      "title": "Tiny home in Kissimmee",
      "subtitle": "Brand-new 2BR/2BA tiny home, with a pool, a clubhouse, and free parking",
      "rating": 4.95,
      "reviews_count": 132,
      "display_price": "$352 for 3 nights, originally $387",
      "discounted_price": "$352",
      "original_price": "$387",
      "price_qualifier": "for 3 nights",
      "latitude": 28.3274,
      "longitude": -81.3891,
      "badges": [
        "Guest favorite"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6OTYzNjIzNTEyODcwODgxMjQ0/original/2c26adb5-8f40-48b9-b103-ab66b3a23854.jpeg",
        "https://a0.muscache.com/im/pictures/hosting/Hosting-963623512870881244/original/47cdd994-8d3a-4cbb-91e6-97785682fc1a.png",
        "https://a0.muscache.com/im/pictures/hosting/Hosting-963623512870881244/original/b94be6dd-9820-4bda-aff9-9974c5440817.png",
        "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6OTYzNjIzNTEyODcwODgxMjQ0/original/26e2322b-abe1-4935-a29e-a9be7c09880f.jpeg",
        "https://a0.muscache.com/im/pictures/hosting/Hosting-U3RheVN1cHBseUxpc3Rpbmc6OTYzNjIzNTEyODcwODgxMjQ0/original/267c4b60-a231-4378-8e13-82b83b80c9fe.jpeg"
      ]
    },
    {
      "listing_id": "23066558",
      "url": "https://www.airbnb.com/rooms/23066558",
      "title": "Condo in Kissimmee",
      "subtitle": "Resort stay with a pool, a jetted tub, free parking, and a work desk",
      "rating": 4.72,
      "reviews_count": 238,
      "display_price": "$220 for 3 nights, originally $318",
      "discounted_price": "$220",
      "original_price": "$318",
      "price_qualifier": "for 3 nights",
      "latitude": 28.3315,
      "longitude": -81.5967,
      "badges": [
        "Superhost"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/82eb352d-3126-432d-9e77-80e2a883f1e6.jpg",
        "https://a0.muscache.com/im/pictures/a8bf825f-e450-4e47-9c3d-e3e32667ff24.jpg",
        "https://a0.muscache.com/im/pictures/79a07c8c-c723-4a8d-8b3e-b08f85d222d9.jpg",
        "https://a0.muscache.com/im/pictures/ef258bcf-8231-4e72-9c78-6fba9e96eac2.jpg",
        "https://a0.muscache.com/im/pictures/3a3a6832-9ff0-4af1-8e77-a3c53bdfbd77.jpg"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Orlando"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
