# Skyscanner Flight Details API: Python example

Retrieve detailed flight itineraries, route duration, direct operating airlines, and airline contact details on Skyscanner.

A working Python example for the DataGuru **Skyscanner Flight Details API**, a Skyscanner scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/skyscanner-flight-details/
- Documentation: https://dataguru.cc/documentation/skyscanner-flight-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/flights/details`
- Price: $0.0016 per successful request ($1.60 per 1,000). New accounts get $1.00 of free credit.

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
| `airline_query` | string | no | Airline name or flight query, e.g. Emirates, British Airways Default: `Emirates`. |
| `destination` | string | yes | Destination airport IATA code or city name, e.g. LHR, JFK |
| `origin` | string | yes | Departure airport IATA code or city name, e.g. DXB, LHR |

## Response

Top-level fields: `query`, `origin`, `destination`, `heading`, `url`, `route_stats`, `direct_airlines`, `total_matched`, `primary_flight`, `booking_contact`, `matched_flights`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "DXB",
  "origin": "DXB",
  "destination": "LHR",
  "heading": "Cheap Flights from Dubai (DXB) to London Heathrow (LHR)",
  "url": "https://www.skyscanner.net/routes/dxb/lhr/",
  "route_stats": {
    "cheapest_flight_found": "£147",
    "cheapest_month_to_fly": "February",
    "average_flight_time": "8 hrs",
    "most_popular_airline": "Emirates",
    "average_flights_per_week": "224"
  },
  "direct_airlines": [
    "Emirates",
    "British Airways",
    "Virgin Atlantic",
    "Ryanair",
    "easyJet"
  ],
  "total_deals_scraped": 16,
  "primary_flight": {
    "airline": "Royal Air Maroc",
    "price": "£147",
    "departure_date": "Tue, 16 Feb",
    "stops": "1 stop",
    "outbound": "indirect flight with Royal Air Maroc, departs from Dubai on Tue, 16 Feb, arriving in London Heathrow",
    "booking_url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20270216?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131854%2AI%2ADXB%2ALHR%2A20270216%2Actuk%2AAT&pq_prevCurrency=GBP&pq_prevPrice=147"
  },
  "airline_matched": true,
  "booking_contact": {
    "airline": "Royal Air Maroc",
    "official_website": "https://www.google.com/search?q=Royal+Air+Maroc+official+website",
    "booking_url": "https://www.google.com/search?q=Book+Royal+Air+Maroc+flight+ticket",
    "customer_support": "Check official website"
  },
  "flights": [
    {
      "airline": "Royal Air Maroc",
      "price": "£147",
      "departure_date": "Tue, 16 Feb",
      "stops": "1 stop",
      "outbound": "indirect flight with Royal Air Maroc, departs from Dubai on Tue, 16 Feb, arriving in London Heathrow",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20270216?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131854%2AI%2ADXB%2ALHR%2A20270216%2Actuk%2AAT&pq_prevCurrency=GBP&pq_prevPrice=147"
    },
    {
      "airline": "Royal Air Maroc",
      "price": "£148",
      "departure_date": "Fri, 23 Apr",
      "stops": "1 stop",
      "outbound": "indirect flight with Royal Air Maroc, departs from Dubai on Fri, 23 Apr, arriving in London Heathrow",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20270423?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612082136%2AI%2ADXB%2ALHR%2A20270423%2Actuk%2AAT&pq_prevCurrency=GBP&pq_prevPrice=148"
    },
    {
      "airline": "Royal Air Maroc",
      "price": "£148",
      "departure_date": "Tue, 12 Oct",
      "stops": "1 stop",
      "outbound": "indirect flight with Royal Air Maroc, departs from Dubai on Tue, 12 Oct, arriving in London Heathrow",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20271012?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131640%2AI%2ADXB%2ALHR%2A20271012%2Aoojo%2AAT&pq_prevCurrency=GBP&pq_prevPrice=148"
    }
  ],
  "alternative_airports": [
    {
      "airport": "London City",
      "price": "£200",
      "url": "https://www.skyscanner.net/transport/flights/DXB/LCY/20270202?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612122131%2AI%2ADXB%2ALCY%2A20270202%2Amtuk%2AVF&pq_prevCurrency=GBP&pq_prevPrice=200"
    },
    {
      "airport": "London Heathrow",
      "price": "£147",
      "url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20270216?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131854%2AI%2ADXB%2ALHR%2A20270216%2Actuk%2AAT&pq_prevCurrency=GBP&pq_prevPrice=147"
    },
    {
      "airport": "London Gatwick",
      "price": "£119",
      "url": "https://www.skyscanner.net/transport/flights/DXB/LGW/20271020?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131640%2AI%2ADXB%2ALGW%2A20271020%2Awauk%2AXQ&pq_prevCurrency=GBP&pq_prevPrice=119"
    }
  ],
  "travel_faqs": [
    "How much are return flights from Dubai to London Heathrow?",
    "How long does it take to fly from Dubai to London Heathrow?",
    "Which airlines fly direct from Dubai to London Heathrow?",
    "How many flights are there a week from Dubai to London Heathrow?",
    "When is the cheapest time to fly from Dubai to London Heathrow?"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Skyscanner Flight Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/skyscanner/flights/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "LHR", "origin": "DXB"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
