# Airbnb Hotels Search API: Python example

Search boutique and hotel listings on Airbnb with ratings, pricing, and availability.

A working Python example for the DataGuru **Airbnb Hotels Search API**, a Airbnb scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/airbnb-hotels/
- Documentation: https://dataguru.cc/documentation/airbnb-hotels/
- Endpoint: `POST https://api.dataguru.cc/api/v1/airbnb/hotels`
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
| `adults` | integer | no | Number of adult guests Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City or region, e.g. Paris, France |
| `page` | integer | no | Page number Default: `1`. |

## Response

Top-level fields: `query`, `url`, `page`, `adults`, `date_range`, `total_hotels_available`, `hotels`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "Paris, France",
  "url": "https://www.airbnb.com/s/Paris--France/homes?room_types%5B%5D=Hotel+room&adults=2&checkin=2027-01-15&checkout=2027-01-18",
  "page": 1,
  "adults": 2,
  "date_range": {
    "check_in": "2027-01-15",
    "check_out": "2027-01-18"
  },
  "total_hotels_available": 18,
  "hotels": [
    {
      "hotel_id": "1684804326998336976",
      "room_listing_id": "1663802454856894547",
      "url": "https://www.airbnb.com/rooms/1663802454856894547",
      "hotel_name": "Staycity Aparthotels Paris La Defense",
      "location": "Hotel in Courbevoie",
      "room_name": "Staycity Aparthotels Paris La Defense, Studio Apa.",
      "room_type_disclaimer": "This discount is available because you are staying for 3 days.",
      "rating": 4.78,
      "reviews_count": 120,
      "available_for_stay": true,
      "pricing": {
        "display_total": "$257 for 3 nights, originally $307",
        "discounted_price": "$257",
        "original_price": "$307",
        "qualifier": "for 3 nights",
        "price_breakdown": [
          {
            "description": "3 nights x $100.30",
            "price": "$300.89"
          },
          {
            "description": "Long stay discount",
            "price": "-$50.14"
          }
        ]
      },
      "latitude": 48.891,
      "longitude": 2.2555,
      "badges": [
        "Featured hotel"
      ],
      "promotions": [
        "+$37 Airbnb credit",
        "Free cancellation options"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/d404ac4f-e059-4ecf-8a4e-c037cbb998d0.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/68c1bcdf-a855-4f1f-ae21-5db62e9147fe.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/559d5343-d6f9-4ee4-b35b-976f5ff19e31.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/c7291089-e727-4d70-90f4-6454ceffb2f6.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1684804326998336976/original/64353835-d1bf-4405-ad5c-2b03d6b7414d.jpeg"
      ]
    },
    {
      "hotel_id": "1608222363883886785",
      "room_listing_id": "1268079887316004260",
      "url": "https://www.airbnb.com/rooms/1268079887316004260",
      "hotel_name": "Lilas Blanc",
      "location": "Hotel in 15th Arrondissement",
      "room_name": "Lilas Blanc, Comfort Room",
      "room_type_disclaimer": "Comfort Room",
      "rating": 4.66,
      "reviews_count": 663,
      "available_for_stay": true,
      "pricing": {
        "display_total": "$437 for 3 nights",
        "discounted_price": null,
        "original_price": null,
        "qualifier": "for 3 nights",
        "price_breakdown": [
          {
            "description": "3 nights x $133.48",
            "price": "$400.43"
          },
          {
            "description": "Resort fee",
            "price": "$35.64"
          }
        ]
      },
      "latitude": 48.8483,
      "longitude": 2.2983,
      "badges": [
        "Featured hotel"
      ],
      "promotions": [
        "+$60 Airbnb credit",
        "Pay $0 today",
        "Free cancellation"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/37b6f161-6437-4f85-9ee5-d43411bb2fa6.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/8ba88c30-beef-4995-a711-081d9de47a7d.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/5d2c858c-f935-4a30-991f-a3dfd66ecc73.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/1c4351b9-d0b4-4f2c-ac9c-71a79d81dcd9.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1608222363883886785/original/cce6b824-3ea9-4b19-865e-6cf1b9b0e1ea.jpeg"
      ]
    },
    {
      "hotel_id": "1639144382188417712",
      "room_listing_id": "1608075935866617920",
      "url": "https://www.airbnb.com/rooms/1608075935866617920",
      "hotel_name": "Hotel Beaugency",
      "location": "Hotel in 7th Arrondissement",
      "room_name": "Hotel Beaugency, The classic double",
      "room_type_disclaimer": "The classic double",
      "rating": 4.73,
      "reviews_count": 147,
      "available_for_stay": true,
      "pricing": {
        "display_total": "$565 for 3 nights",
        "discounted_price": null,
        "original_price": null,
        "qualifier": "for 3 nights",
        "price_breakdown": [
          {
            "description": "3 nights x $176.13",
            "price": "$528.38"
          },
          {
            "description": "Resort fee",
            "price": "$35.64"
          }
        ]
      },
      "latitude": 48.8567,
      "longitude": 2.3073,
      "badges": [
        "Featured hotel"
      ],
      "promotions": [
        "+$79 Airbnb credit",
        "Pay $0 today",
        "Free cancellation"
      ],
      "photos": [
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/a43df998-2f0f-4ee7-a673-08787a722361.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/5f56156e-6c6f-4172-bf1c-4a8b258a92fe.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/9232f797-020d-4f41-81bb-836ac69ccd67.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/b10958fb-eb80-4645-a117-6c7e0b140bdd.jpeg",
        "https://a0.muscache.com/im/pictures/BnbProperty/BnbProperty-1639144382188417712/original/fb956ce0-52a9-45c5-bd73-98c50df165bf.jpeg"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Airbnb Hotels Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/airbnb/hotels" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Paris, France"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
