# Yelp Business Search API: Python example

Search local businesses and restaurants on Yelp by keyword and location, extracting names, ratings, review counts, price tiers, categories, status, snippets and photos from the first page of results.

A working Python example for the DataGuru **Yelp Business Search API**, a Yelp scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/yelp-search/
- Documentation: https://dataguru.cc/documentation/yelp-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/search`
- Price: $0.014 per successful request ($14.00 per 1,000). New accounts get $1.00 of free credit.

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
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `location` | string | no | City, neighborhood, or ZIP code (e.g. San Francisco, CA) |
| `query` | string | yes | Search term (e.g. coffee, pizza) or full Yelp search URL |

## Response

Top-level fields: `search_query`, `location`, `start`, `heading`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_query": "pizza",
  "location": "New York, NY",
  "start": 0,
  "heading": "Top 10 Best pizza Near New York, New York (Updated 2026)",
  "total_results": 14,
  "results": [
    {
      "position": 3,
      "business_name": "Nolita Pizza",
      "business_slug": "nolita-pizza-new-york-2",
      "url": "https://www.yelp.com/biz/nolita-pizza-new-york-2",
      "is_sponsored": true,
      "rating": 4.5,
      "review_count": 436,
      "price_range": "$",
      "neighborhood": "Nolita",
      "categories": [
        "Pizza",
        "Gluten-Free",
        "Italian"
      ],
      "status": "Closed until 11:00 AM",
      "snippet": "\"Regina Napoletana - Amazingly good! One of the best slices I've ever had\"",
      "photo_url": "https://s3-media0.fl.yelpcdn.com/bphoto/mXTmQPNzaHxt-qY2NxwN4A/ls.jpg"
    },
    {
      "position": 9,
      "business_name": "Rubirosa",
      "business_slug": "rubirosa-new-york-2",
      "url": "https://www.yelp.com/biz/rubirosa-new-york-2",
      "is_sponsored": false,
      "rating": 4.3,
      "review_count": 38,
      "price_range": "$$",
      "neighborhood": "Nolita",
      "categories": [
        "Italian",
        "Pizza"
      ],
      "status": "Closed until 11:00 AM",
      "snippet": "\"Extremely delicious pizza . The pasta was also amazing. Easily the best pizza I've ever had.\"",
      "photo_url": "https://s3-media0.fl.yelpcdn.com/bphoto/l0Phrnhhj78RFiDhLIOUyQ/ls.jpg"
    },
    {
      "position": 14,
      "business_name": "2 Doors Cafe & Pizzeria",
      "business_slug": "2-doors-cafe-and-pizzeria-new-york-3",
      "url": "https://www.yelp.com/biz/2-doors-cafe-and-pizzeria-new-york-3",
      "is_sponsored": true,
      "rating": 4.9,
      "review_count": 11,
      "price_range": "",
      "neighborhood": "Murray Hill",
      "categories": [
        "Pizza",
        "Cafes",
        "Breakfast & Brunch"
      ],
      "status": "Open until 11:00 PM",
      "snippet": "2 Doors Cafe & Pizzeria, One neighborhood, Endless Flavor. Your New Neighborhood Favorite Is Here! | 2 Doors Cafe & Pizzeria From your morning coffee…",
      "photo_url": "https://s3-media0.fl.yelpcdn.com/bphoto/oHCzRJ2ODiUO9LmHfNzXRw/ls.jpg"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yelp Business Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yelp/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "pizza", "location": "New York, NY"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
