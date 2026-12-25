# Kayak Stays Search API: Python example

Search hotels and stays, nightly rates, ratings, filters, and seasonal prices on Kayak.

A working Python example for the DataGuru **Kayak Stays Search API**, a Kayak scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/kayak-stays-search/
- Documentation: https://dataguru.cc/documentation/kayak-stays-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/kayak/stays/search`
- Price: $0.0007 per successful request ($0.70 per 1,000). New accounts get $1.00 of free credit.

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
  "location": "New York",
  "url": "https://www.kayak.com/New-York-Hotels.15830.hotel.ksp",
  "canonical_url": "https://www.kayak.com/New-York-Hotels.15830.hotel.ksp",
  "heading": "New York hotels",
  "lowest_offer": {
    "service": "Hotels in New York",
    "low_price": "$310",
    "currency": "USD"
  },
  "seasonal_pricing": {
    "low_season": "January",
    "high_season": "October",
    "average_price_weeknight": "$471",
    "average_price_weekend_night": "$472"
  },
  "total_hotels": 33,
  "hotels": [
    {
      "name": "Hyatt Place New York/Chelsea",
      "url": "https://www.kayak.com/New-York-Hotels-Hyatt-Place-New-York-Chelsea.7217408.ksp",
      "neighborhood": "Chelsea",
      "star_rating": "4",
      "review_score": "8.1",
      "review_label": "Very good",
      "review_count": "10300",
      "price": "$405+",
      "freebies": [
        "Free Wi-Fi",
        "Pet friendly",
        "Spa"
      ],
      "image_url": "https://content.r9cdn.net/rimg/himg/88/f2/94/ice-7217408-90d365-505574.jpg?width=335&height=268&crop=true",
      "telephone": "+1 555-0100",
      "address": "140 West 24th Street",
      "geo": {},
      "description": "Luxurious Accommodations\\nHyatt Place New York Chelsea offers modern rooms with flat-screen TVs, private bathrooms, and air conditioning. Convenient Amenities\\nGuests can enjoy the on-property Restaurant and Bar, 24-hour fitness centre, business centre, and a 24-hour Market offering drinks and snacks. Prime Location\\nLocated just 3 km from the United Nations Headquarters and 7 km from the…"
    },
    {
      "name": "Virgin Hotels New York City",
      "url": "https://www.kayak.com/New-York-Hotels-Virgin-Hotels-New-York-City.1070572991.ksp",
      "neighborhood": "Midtown",
      "star_rating": "5",
      "review_score": "7.9",
      "review_label": "Good",
      "review_count": "1248",
      "price": "$482+",
      "freebies": [
        "Free Wi-Fi",
        "Pool",
        "Pet friendly",
        "Spa"
      ],
      "image_url": "https://content.r9cdn.net/rimg/himg/81/11/6a/leonardo-1070572991-2554370-758760.jpg?width=335&height=268&crop=true",
      "telephone": "+1 555-0100",
      "address": "1227 Broadway",
      "geo": {},
      "description": "Luxurious Amenities and Features Virgin Hotels New York City offers a range of luxurious amenities including a fitness centre, garden, terrace, and an on-site restaurant. With free WiFi and room service, guests can enjoy a comfortable and convenient stay. Stunning Views and Comfortable Accommodation Guests can choose rooms with sea views and each room comes equipped with a safety deposit box. The…"
    },
    {
      "name": "Element New York Times Square West",
      "url": "https://www.kayak.com/New-York-Hotels-Element-New-York-Times-Square-West.351208.ksp",
      "neighborhood": "Hell's Kitchen",
      "star_rating": "3",
      "review_score": "8.0",
      "review_label": "Very good",
      "review_count": "14825",
      "price": "$395+",
      "freebies": [
        "Free Wi-Fi",
        "Pet friendly",
        "Spa"
      ],
      "image_url": "https://content.r9cdn.net/rimg/himg/08/85/92/leonardo-351208-698626-730136.jpg?width=335&height=268&crop=true",
      "telephone": "+1 555-0100",
      "address": "311 West 39th Street",
      "geo": {},
      "description": "Discover Element Times Square, a contemporary high-rise hotel in the heart of Manhattan offering 411 stylish studio accommodations designed for extended stays. Each room includes a fully equipped kitchen, plush Heavenly Beds by Westin, spa-like bathrooms, and eco-friendly Pharmacopia bath products. Start each morning with a complimentary hot breakfast and take advantage of on-site amenities…"
    }
  ],
  "popular_filters": [
    {
      "title": "Near Times Square",
      "summary": "M Social Hotel New York Times Square, Luma Hotel - Times Square and 242 more"
    },
    {
      "title": "Hotels with free cancellation",
      "summary": "Explore hotel deals with free cancellation in the area"
    },
    {
      "title": "Hotels with a pool",
      "summary": "Virgin Hotels New York City, Hotel Indigo Lower East Side New York By IHG and 3 more"
    }
  ],
  "editorial_top_hotels": [
    {
      "rank": "Rank #1",
      "name": "The Plaza Hotel",
      "price_range": "$1,022-$10,419/night",
      "address": "768 Fifth Avenue",
      "summary": "Located on the southern edge of Central Park, this iconic New York City landmark has been welcoming families for more than a century. With 280 spacious French-inspired rooms, elegant decor, and a host of family-friendly amenities, including a kids’ menu and a toy-filled welcome basket, The Plaza is the perfect choice for families looking for luxury and convenience.",
      "url": "https://www.kayak.com/New-York-Hotels-The-Plaza-Hotel.135506.ksp"
    },
    {
      "rank": "Rank #2",
      "name": "The Langham, New York, Fifth Avenue",
      "price_range": "$74-$9,413/night",
      "address": "400 Fifth Avenue",
      "summary": "Located in Midtown, The Langham, New York, Fifth Avenue offers spacious family rooms and suites, creating a comfortable home-away-from-home experience. The hotel regularly offers kid-friendly packages that include colorful tents set up in the rooms, welcome gifts, and a family-friendly movie night. Adults can enjoy Italian cuisine at Ai Fiori or work out in the well-equipped fitness center. The…",
      "url": "https://www.kayak.com/New-York-Hotels-The-Langham-New-York-Fifth-Avenue.341920.ksp"
    },
    {
      "rank": "Rank #3",
      "name": "The St. Regis New York",
      "price_range": "$715-$11,733/night",
      "address": "Two East 55th St",
      "summary": "If you’re looking for the ultimate luxury experience in New York City, look no further than the St. Regis. This historic Midtown icon offers opulent rooms and suites with Waterford crystal chandeliers, sumptuous fabrics, crown moldings, and breathtaking city views. Amenities include butler services, a luxury house car, and a concierge team working as hard as possible to ensure your stay is…",
      "url": "https://www.kayak.com/New-York-Hotels-The-St-Regis-New-York.342001.ksp"
    }
  ],
  "faqs": [
    {
      "question": "Where to stay in New York?",
      "answer": "We've recorded a higher demand for hotels in <a href=\"/New-York-Hotels_Manhattan.N218452.15830.hotel.ksp\">Manhattan</a>, <a href=\"/New-York-Hotels_Midtown.N210988.15830.hotel.ksp\">Midtown</a>, and close to <a href=\"/New-York-Hotels_Times-Square.L5515.15830.hotel.ksp\">Times Square</a>."
    },
    {
      "question": "What are the best hotels near Times Square?",
      "answer": "<a href=\"/New-York-Hotels-M-Social-Hotel-New-York-Times-Square.31662.ksp\">M Social Hotel New York Times Square</a>, <a href=\"/New-York-Hotels-Luma-Hotel---Times-Square.2677614.ksp\">Luma Hotel - Times Square</a> and <a href=\"/New-York-Hotels-Club-Quarters-Hotel-Midtown.35660.ksp\">Club Quarters Hotel Times Square - Midtown, New York</a> are very popular with users who want to stay within walking…"
    },
    {
      "question": "How do I find a good hotel in the Times Square area?",
      "answer": "The Times Square area offers a wide range of hotels, like the <a href=\"https://www.kayak.com/New-York-Hotels-Hyatt-Centric-Times-Square-New-York.561844.ksp\">Hyatt Centric Times Square New York</a>, which is a 4-star hotel in a great location with views of Times Square and Rockefeller Center. Similarly, The <a…"
    }
  ],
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
