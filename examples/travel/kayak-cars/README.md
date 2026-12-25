# Kayak Car Rentals API: Python example

Scrape car rental deals, vehicle class comparisons, agency reviews, and branches from Kayak.

A working Python example for the DataGuru **Kayak Car Rentals API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-cars/
- Documentation: https://dataguru.cc/documentation/kayak-cars/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/cars`
- Price: $0.0009 per successful request ($0.90 per 1,000). New accounts get $1.00 of free credit.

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
| `location` | string | yes | City name, airport IATA code, or Kayak .cars.ksp URL |

## Response

Top-level fields: `location`, `url`, `canonical_url`, `heading`, `base_offer`, `market_stats`, `total_car_deals`, `car_deals`, `vehicle_type_comparison`, `insights_and_trends`, `total_agencies`, `rental_agencies`, `faqs`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "location": "LAX",
  "url": "https://www.kayak.com/Cheap-Los-Angeles-Car-Rentals.16078.cars.ksp",
  "canonical_url": "https://www.kayak.com/Cheap-Los-Angeles-Car-Rentals.16078.cars.ksp",
  "heading": "Los Angeles car rentals from $11/day",
  "base_offer": {
    "name": "Car rentals in Los Angeles",
    "lowest_price": 11.390000343322754,
    "currency": "USD"
  },
  "market_stats": {
    "small_cars_range": "$28 - $41",
    "all_car_types_range": "$60 - $81",
    "most_popular_agency": "Ace",
    "most_popular_car_type": "Medium",
    "average_price": "$31/day",
    "good_deal": "$23/day"
  },
  "total_car_deals": 12,
  "car_deals": [
    {
      "model": "Toyota Yaris",
      "category": "Small",
      "passengers": "2",
      "bags": "2",
      "doors": "4-5",
      "price": "$11/day",
      "agency": "mexrentacar"
    },
    {
      "model": "Mazda Mazda2",
      "category": "Small",
      "passengers": "4",
      "bags": "2",
      "doors": "2/4",
      "price": "$13/day",
      "agency": "zoomrentals"
    },
    {
      "model": "Nissan Versa",
      "category": "Medium",
      "passengers": "5",
      "bags": "3",
      "doors": "2/4",
      "price": "$13/day",
      "agency": "zoomrentals"
    }
  ],
  "vehicle_type_comparison": [
    {
      "category_question": "How much does it cost to rent a small car in Los Angeles?",
      "summary": "Small car rentals in Los Angeles typically cost around $36 per day. The best time to book is January, when prices average $28 per day which is about 23% less than the yearly average. Small cars are usually 48% cheaper than the average rental in Los Angeles, making them ideal for budget-conscious travelers."
    },
    {
      "category_question": "How much does it cost to rent a medium car in Los Angeles?",
      "summary": "Medium car rentals in Los Angeles typically cost around $69 per day. The best time to book is November, when prices average $56 per day which is about 19% less than the yearly average. Medium cars are usually the same price as an average rental in Los Angeles."
    },
    {
      "category_question": "How much does it cost to rent a large car in Los Angeles?",
      "summary": "Large car rentals in Los Angeles typically cost around $60 per day. The best time to book is January, when prices average $50 per day which is about 17% less than the yearly average. Large cars can be 14% cheaper than the average rental in Los Angeles, offering more comfort for longer trips at a valuable price."
    }
  ],
  "insights_and_trends": [
    {
      "question": "How far in advance should you book a rental car in Los Angeles?",
      "answer": "You should book your rental car in Los Angeles around 7 days before your trip in order to get a below-average price."
    },
    {
      "question": "What is the cheapest car rental company in Los Angeles?",
      "answer": "In the past 72 hours, the cheapest rental cars were found at Fox ($12/day), Europcar ($12/day) and Zoom Rent A Car ($13/day). The cheapest rental car price was found at Fox, 5500 W Century Boulevard (8.3 mi from city center)."
    },
    {
      "question": "What is the most popular rental car in Los Angeles?",
      "answer": "Rentals in the SUV category (Chevrolet Tahoe or similar) are the most popular option in Los Angeles, costing $80/day on average. Some users have found deals as low as $31/day."
    }
  ],
  "total_agencies": 78,
  "rental_agencies": [
    {
      "name": "Hertz",
      "rating_score": "5.5",
      "rating_label": "Fair",
      "review_summary": "Read 228 reviews",
      "category_scores": {
        "cleanliness": "6.7",
        "comfort": "6.6",
        "pick_up_drop_off": "5.5",
        "value_for_money": "5.9"
      },
      "location_count": 24,
      "branches": [
        {
          "street": "10170 Mason Ave.",
          "postal_code": "91311",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        },
        {
          "street": "10603 Venice Blvd",
          "postal_code": "90034",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        }
      ]
    },
    {
      "name": "Avis",
      "rating_score": "5.4",
      "rating_label": "Fair",
      "review_summary": "Read 126 reviews",
      "category_scores": {
        "cleanliness": "6.5",
        "comfort": "6.6",
        "pick_up_drop_off": "5.4",
        "value_for_money": "5.8"
      },
      "location_count": 12,
      "branches": [
        {
          "street": "11656 Ventura Boulevard",
          "postal_code": "91604",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        },
        {
          "street": "11901 Santa Monica Boulevard",
          "postal_code": "90025",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        }
      ]
    },
    {
      "name": "Budget",
      "rating_score": "5.2",
      "rating_label": "Fair",
      "review_summary": "Read 265 reviews",
      "category_scores": {
        "cleanliness": "6.4",
        "comfort": "6.4",
        "pick_up_drop_off": "5.3",
        "value_for_money": "5.5"
      },
      "location_count": 13,
      "branches": [
        {
          "street": "11656 Ventura Boulevard",
          "postal_code": "91604",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        },
        {
          "street": "11901 Santa Monica Boulevard",
          "postal_code": "90025",
          "city": "Los Angeles",
          "country": "United States",
          "telephone": "+1 555-0100"
        }
      ]
    }
  ],
  "faqs": [
    {
      "question": "How much does it cost to rent a car in Los Angeles?",
      "answer": "On average a rental car in Los Angeles costs $31 per day. But prices differ between operators and you can save money through a price comparison of car rental deals from different agencies. The cheapest price for a car rental in Los Angeles found in the last 2 weeks is $15."
    },
    {
      "question": "Which car rental companies are at Los Angeles airport (LAX)?",
      "answer": "Car rental companies onsite at Los Angeles airport include Ace, Midway, Economy Rent a Car, MEXRENTACAR, FlexWays, Priceless, NextCar, U-Save, Routes Car & Truck Rentals and EL8 Luxury Car Rental."
    },
    {
      "question": "Which car rental companies will pick you up at Los Angeles airport (LAX)?",
      "answer": "Car rental companies that offer shuttle or pick-up services from Los Angeles airport to off-airport locations include Midway, Economy Rent a Car, Priceless, U-Save, Advantage, Budget, Avis, Thrifty, NU Car, and Sixt."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Kayak Car Rentals",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/kayak/cars" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "LAX"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
