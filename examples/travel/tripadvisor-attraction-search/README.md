# TripAdvisor Attraction Search API: Python example

Search TripAdvisor for a destination and get its ranked things to do with traveler ratings, review counts, categories, neighborhoods, ticket prices, descriptions and photos.

A working Python example for the DataGuru **TripAdvisor Attraction Search API**, a TripAdvisor scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tripadvisor-attraction-search/
- Documentation: https://dataguru.cc/documentation/tripadvisor-attraction-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tripadvisor/attractions/search`
- Price: $0.0076 per successful request ($7.60 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of attractions to return (1-90). Default: `30`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `query` | string | yes | Destination to search, e.g. "Singapore" or "Paris, France", or a TripAdvisor Things to Do URL. |

## Response

Top-level fields: `query`, `destination`, `total_results`, `count`, `results`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "Singapore",
  "destination": {
    "geo_id": "294265",
    "name": "Singapore Singapore, Asia",
    "title": "Top 15 Things to Do in Singapore, Singapore - Singapore Attractions",
    "latitude": null,
    "longitude": null,
    "url": "https://www.tripadvisor.com/Attractions-g294265-Activities-Singapore.html"
  },
  "total_results": 4369,
  "count": 30,
  "results": [
    {
      "rank": 1,
      "location_id": "2149128",
      "geo_id": "294265",
      "name": "Gardens by the Bay",
      "url": "https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html",
      "rating": 4.7,
      "review_count": 62650,
      "categories": [
        "Points of Interest & Landmarks",
        "Gardens"
      ],
      "neighborhood": "Marina Bay",
      "open_status": "Open now",
      "price_from": 10.0,
      "price_currency": "USD",
      "price_text": "Admission tickets from $10",
      "description": "An integral part of Singapore's \"City in a Garden\" vision, Gardens by the Bay spans a total of 101 hectares of prime land at the heart of Singapore's new downtown - Marina Bay. Comprising three waterfront",
      "review_snippet": "",
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/05/d9/0e/f0/gardens-by-the-bay.jpg?w=500&h=-1&s=1",
      "award": "Travelers' Choice 2026 Winner",
      "latitude": null,
      "longitude": null
    },
    {
      "rank": 2,
      "location_id": "310900",
      "geo_id": "294265",
      "name": "Singapore Botanic Gardens",
      "url": "https://www.tripadvisor.com/Attraction_Review-g294265-d310900-Reviews-Singapore_Botanic_Gardens-Singapore.html",
      "rating": 4.7,
      "review_count": 20268,
      "categories": [
        "Parks",
        "Gardens"
      ],
      "neighborhood": "Tanglin",
      "open_status": "Open now",
      "price_from": 12.0,
      "price_currency": "USD",
      "price_text": "Admission tickets from $12",
      "description": "",
      "review_snippet": "IMO, the fantastic National Orchid Garden inside the larger Botanic Gardens is well-worth the admission fee.",
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/11/7f/e5/ce/beautiful-botanic-gardens.jpg?w=500&h=400&s=1",
      "award": "Travelers' Choice 2026 Winner",
      "latitude": null,
      "longitude": null
    },
    {
      "rank": 9,
      "location_id": "678639",
      "geo_id": "294265",
      "name": "Singapore Flyer",
      "url": "https://www.tripadvisor.com/Attraction_Review-g294265-d678639-Reviews-Singapore_Flyer-Singapore.html",
      "rating": 4.4,
      "review_count": 17540,
      "categories": [
        "Points of Interest & Landmarks",
        "Observation Decks & Towers"
      ],
      "neighborhood": "Marina Bay",
      "open_status": "Open now",
      "price_from": 36.0,
      "price_currency": "USD",
      "price_text": "Admission tickets from $36",
      "description": "At 165 metres tall, Singapore Flyer is a masterpiece of urban architecture and engineering that showcases not only the mesmerizing cosmopolitan cityscape of the tropical Lion City, but even the surrounding",
      "review_snippet": "",
      "image": "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/2f/ad/1f/18/singapore-flyer.jpg?w=500&h=400&s=1",
      "award": "Travelers' Choice 2026 Winner",
      "latitude": null,
      "longitude": null
    }
  ],
  "time_taken": 67.49,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TripAdvisor Attraction Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tripadvisor/attractions/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Singapore"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
- [OpenTable Restaurant Search](../../travel/opentable-restaurant-search/) (https://dataguru.cc/apis/opentable-restaurant-search/)
