# Hotels.com Deals API: Python example

Scrape discounted hotel deals, member prices, ratings, and nightly rates from Hotels.com deal pages.

A working Python example for the DataGuru **Hotels.com Deals API**, a Hotels.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/hotels-com-deals/
- Documentation: https://dataguru.cc/documentation/hotels-com-deals/
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/deals`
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
| `deal_type` | string | no | Deal category (last-minute, free-cancellation, deals) or full Hotels.com deals URL Default: `last-minute`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |

## Response

Top-level fields: `deal_type`, `url`, `heading`, `total_deals`, `deals`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "deal_type": "string",
  "url": "https://example.com/...",
  "heading": "string",
  "total_deals": 0,
  "deals": [
    {
      "hotel_id": "1234567890",
      "name": "string",
      "city": "string",
      "vip_access": false,
      "member_price_available": false,
      "rating": 0.0,
      "rating_label": "string",
      "reviews_count": 0,
      "nightly_price": "string",
      "total_price": "string",
      "original_price": "string",
      "image_url": "https://example.com/...",
      "url": "https://example.com/..."
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Hotels.com Deals",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/hotels-com/deals" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
