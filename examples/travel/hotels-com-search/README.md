# Hotels.com Search API: Python example

Search hotels and stays on Hotels.com with nightly prices, total stay rates, ratings, and popular filters.

A working Python example for the DataGuru **Hotels.com Search API**, a Hotels.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/hotels-com-search/
- Documentation: https://dataguru.cc/documentation/hotels-com-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/search`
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
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City, destination, or Hotels.com search URL, e.g. Dubai |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |

## Response

Top-level fields: `destination`, `url`, `heading`, `check_in`, `check_out`, `adults`, `total_results`, `hotels`, `popular_filters`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "destination": "Dubai",
  "url": "https://www.hotels.com/Hotel-Search?destination=Dubai&adults=2&locale=en_US&siteid=300000001&startDate=2027-01-15&endDate=2027-01-18",
  "heading": "Dubai Hotel Search Results",
  "check_in": "2027-01-15",
  "check_out": "2027-01-18",
  "adults": 2,
  "total_results": 9,
  "hotels": [
    {
      "hotel_id": "3470648736",
      "name": "Mandarin Oriental Downtown, Dubai",
      "url": "https://www.hotels.com/ho3470648736/",
      "neighborhood": "Dubai",
      "highlights": [
        "2 indoor pools",
        "Spa",
        "Bar and lounge"
      ],
      "rating": 10.0,
      "rating_label": "Loved by guests",
      "reviews_count": 71,
      "pricing": {
        "nightly_rate": "$738 nightly",
        "total_price": "$2,483 total",
        "previous_price": null,
        "discount": "VIP Access"
      },
      "is_sponsored": true,
      "thumbnail_url": "https://images.trvl-media.com/lodging/109000000/108430000/108426600/108426523/acd0ac7f.jpg?impolicy=resizecrop&ra=fit&rw=455&rh=455",
      "coordinates": {
        "latitude": null,
        "longitude": null
      }
    },
    {
      "hotel_id": "328432",
      "name": "Media One Hotel Dubai, WorldHotels Crafted",
      "url": "https://www.hotels.com/ho328432/media-one-hotel-dubai-dubai-united-arab-emirates/",
      "neighborhood": "Dubai",
      "highlights": [
        "Bar and lounge",
        "British restaurant",
        "Outdoor pool"
      ],
      "rating": 8.6,
      "rating_label": "Excellent",
      "reviews_count": 1003,
      "pricing": {
        "nightly_rate": "$149 nightly",
        "total_price": "$509 total",
        "previous_price": null,
        "discount": "VIP Access"
      },
      "is_sponsored": true,
      "thumbnail_url": "https://images.trvl-media.com/lodging/4000000/3030000/3026600/3026573/w5755h3835x5y5-f84d7071.jpg?impolicy=resizecrop&ra=fit&rw=455&rh=455",
      "coordinates": {
        "latitude": null,
        "longitude": null
      }
    },
    {
      "hotel_id": "697523648",
      "name": "Canopy by Hilton Dubai Al Seef",
      "url": "https://www.hotels.com/ho697523648/canopy-by-hilton-dubai-al-seef-dubai-united-arab-emirates/",
      "neighborhood": "Bur Dubai",
      "highlights": [
        "Spa",
        "Bar and lounge",
        "Swimming pool"
      ],
      "rating": 9.0,
      "rating_label": "Wonderful",
      "reviews_count": 320,
      "pricing": {
        "nightly_rate": "$107 nightly",
        "total_price": "$369 total",
        "previous_price": null,
        "discount": null
      },
      "is_sponsored": true,
      "thumbnail_url": "https://images.trvl-media.com/lodging/22000000/21770000/21766400/21766364/0d955347.jpg?impolicy=resizecrop&ra=fit&rw=455&rh=455",
      "coordinates": {
        "latitude": null,
        "longitude": null
      }
    }
  ],
  "popular_filters": [
    "Min",
    "Max",
    "$30, Minimum, Nightly price",
    "$400 and above, Maximum, Nightly price",
    "Any"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Hotels.com Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/hotels-com/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Dubai"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
