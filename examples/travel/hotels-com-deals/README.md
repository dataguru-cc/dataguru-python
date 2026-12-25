# Hotels.com Deals API: Python example

Scrape discounted hotel deals, member prices, ratings, and nightly rates from Hotels.com deal pages.

A working Python example for the DataGuru **Hotels.com Deals API**, a Hotels.com scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/hotels-com-deals/
- Documentation: https://dataguru.cc/documentation/hotels-com-deals/
- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/deals`
- Price: $0.0125 per successful request ($12.50 per 1,000). New accounts get $1.00 of free credit.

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
  "deal_type": "last-minute",
  "url": "https://www.hotels.com/deals/last-minute-hotel-deals?locale=en_US&siteid=300000001",
  "heading": "Last Minute Hotel Deals",
  "total_deals": 10,
  "deals": [
    {
      "hotel_id": "849409",
      "name": "Lucille's Hotel, Restaurant, & Bar",
      "city": "Weatherford",
      "vip_access": false,
      "member_price_available": true,
      "rating": 9.2,
      "rating_label": "Wonderful",
      "reviews_count": 9210733,
      "nightly_price": "$110 nightly",
      "total_price": null,
      "original_price": "Price was $343, see more information about Standard Rate.",
      "image_url": "https://images.trvl-media.com/lodging/1000000/850000/849500/849409/53183b94.jpg?impolicy=fcrop&w=600&h=400&p=1&q=high",
      "url": "https://www.hotels.com/Hotel-Search?startDate=2026-12-25&endDate=2026-12-27&selected=849409&adults=2&guestRating=40&star=20&star=30&star=40&star=50"
    },
    {
      "hotel_id": "1799297",
      "name": "La Quinta Inn & Suites by Wyndham Dodge City",
      "city": "Dodge City",
      "vip_access": false,
      "member_price_available": false,
      "rating": 8.0,
      "rating_label": "Very Good",
      "reviews_count": 80101001,
      "nightly_price": "$104 nightly",
      "total_price": null,
      "original_price": "Price was $310, see more information about Standard Rate.",
      "image_url": "https://images.trvl-media.com/lodging/2000000/1800000/1799300/1799297/286c8dab.jpg?impolicy=fcrop&w=600&h=400&p=1&q=high",
      "url": "https://www.hotels.com/Hotel-Search?startDate=2026-12-25&endDate=2026-12-27&selected=1799297&adults=2&guestRating=40&star=20&star=30&star=40&star=50"
    },
    {
      "hotel_id": "30092973",
      "name": "Frontier Hotel Pawhuska",
      "city": "Pawhuska",
      "vip_access": true,
      "member_price_available": true,
      "rating": 9.6,
      "rating_label": "Exceptional",
      "reviews_count": 96101020,
      "nightly_price": "$163 nightly",
      "total_price": null,
      "original_price": "Price was $480, see more information about Standard Rate.",
      "image_url": "https://images.trvl-media.com/lodging/31000000/30100000/30093000/30092973/56a1777e.jpg?impolicy=fcrop&w=600&h=400&p=1&q=high",
      "url": "https://www.hotels.com/Hotel-Search?startDate=2026-12-25&endDate=2026-12-27&selected=30092973&adults=2&guestRating=40&star=20&star=30&star=40&star=50"
    }
  ],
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
