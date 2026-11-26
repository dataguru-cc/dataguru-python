# Kayak Stays Search API: Python example

Search hotels and stays, nightly rates, ratings, filters, and seasonal prices on Kayak.

A working Python example for the DataGuru **Kayak Stays Search API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-stays-search/
- Documentation: https://dataguru.cc/documentation/kayak-stays-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/stays/search`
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
| `location` | string | yes | City name, airport IATA code, or Kayak .hotel.ksp URL |

## Response

Top-level fields: `location`, `url`, `canonical_url`, `heading`, `lowest_offer`, `seasonal_pricing`, `total_hotels`, `hotels`, `popular_filters`, `editorial_top_hotels`, `faqs`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location": "string",
  "url": "https://example.com/...",
  "canonical_url": "https://example.com/...",
  "heading": "string",
  "lowest_offer": {
    "price": 0.0,
    "currency": "USD",
    "valid_from": "string"
  },
  "seasonal_pricing": {},
  "total_hotels": 0,
  "hotels": [
    {
      "name": "string",
      "url": "https://example.com/...",
      "neighborhood": "string",
      "star_rating": "string",
      "review_score": "string",
      "review_label": "string",
      "review_count": "string",
      "price": "string",
      "freebies": [
        "string"
      ],
      "image_url": "https://example.com/...",
      "telephone": "string",
      "address": "string",
      "geo": {
        "latitude": 0.0,
        "longitude": 0.0
      },
      "description": "string"
    }
  ],
  "popular_filters": [
    {
      "title": "string",
      "summary": "string"
    }
  ],
  "editorial_top_hotels": [
    {
      "rank": "string",
      "name": "string",
      "price_range": "string",
      "address": "string",
      "summary": "string",
      "url": "https://example.com/..."
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Stays Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/stays/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "New York"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
