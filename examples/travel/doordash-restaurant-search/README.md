# DoorDash Restaurant Search API: Python example

Find top DoorDash restaurants delivering in a US city, optionally for a cuisine, dish or name, with ratings, review counts, price level, categories, address, coordinates, delivery time and fee, popular dishes with prices and recent reviews.

A working Python example for the DataGuru **DoorDash Restaurant Search API**, a DoorDash scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/doordash-restaurant-search/
- Documentation: https://dataguru.cc/documentation/doordash-restaurant-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/doordash/restaurants/search`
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
| `city` | string | yes | US city and two-letter state code, e.g. "San Francisco, CA" or "Austin, TX". |
| `limit` | integer | no | Maximum number of restaurants to return (1-50). Default: `50`. |
| `query` | string | no | Optional cuisine, dish or restaurant name, e.g. "pizza", "sushi" or "tacos". Leave empty to list the city's top restaurants. |

## Response

Top-level fields: `city`, `query`, `match_type`, `title`, `count`, `search_url`, `restaurants`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "city": "San Francisco, CA",
  "query": "pizza",
  "match_type": "cuisine",
  "title": "Order the best Pizza near San Francisco, CA",
  "count": 50,
  "search_url": "https://www.doordash.com/food-delivery/san-francisco-ca-restaurants/pizza/",
  "restaurants": [
    {
      "store_id": "66848",
      "name": "Supremo Taliana Pizza",
      "url": "https://www.doordash.com/store/supremo-taliana-pizza-san-francisco-66848/",
      "rating": 4.1,
      "review_count": 1058,
      "review_count_display": "1k+",
      "price_level": 1,
      "categories": [
        "Pizza",
        "Sandwiches"
      ],
      "city": "San Francisco",
      "address": {
        "full": "87 6th St, San Francisco, CA 94103, USA",
        "street": "87 6th Street",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "",
        "country": "United States"
      },
      "latitude": 37.781282,
      "longitude": -122.408878,
      "eta_minutes": 39,
      "distance": "0.9 mi",
      "delivery_fee": "$0 delivery fee",
      "dashpass_eligible": false,
      "offers_pickup": false,
      "sponsored": false,
      "logo": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/02e9cfcf-4c4e-47df-bcfd-3698a84d7e46-retina-large.JPG",
      "popular_items": [
        {
          "item_id": "7811059",
          "name": "Basic Pizza 16\" Large",
          "description": "Six pieces. Bread with cheese in the inside.",
          "price": 24.96,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/02e9cfcf-4c4e-47df-bcfd-3698a84d7e46-retina-large.JPG"
        },
        {
          "item_id": "7807232",
          "name": "Chicken Buffalo Wings",
          "description": "Spicy chicken wings served with ranch dressing.",
          "price": 14.42,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photos/5bf8e6ab-2a5d-4e63-8610-a26cd9d8a486-retina-large.jpg"
        }
      ],
      "reviews": [
        {
          "author": "Zack G",
          "rating": 5,
          "date": "10/05/22",
          "text": "i would die for this deep dish crust and i think about it often,"
        },
        {
          "author": "Peter W",
          "rating": 1,
          "date": "11/01/24",
          "text": "One of the few spots open at 3am. Decided to try their Fettuccine Alfredo Shrimp with garlic bead and was very disappointed. Noodles were overcooked so they were stuck together and unable to be pulled apart. It was like lasagna. Portion was also way too small for $23."
        }
      ],
      "position": 1
    },
    {
      "store_id": "46605145",
      "name": "Bozzo's Pizza 24/7",
      "url": "https://www.doordash.com/store/bozzos-pizza-24%2F7-san-francisco-46605145/",
      "rating": 4.4,
      "review_count": 12,
      "review_count_display": "10+",
      "price_level": 2,
      "categories": [
        "American",
        "Casual Dining"
      ],
      "city": "San Francisco",
      "address": {
        "full": "43 1/2 The Embarcadero, San Francisco, CA 94133, USA",
        "street": "43 1/2 The Embarcadero",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "",
        "country": "United States"
      },
      "latitude": 37.8091107,
      "longitude": -122.4148659,
      "eta_minutes": 57,
      "distance": "3.2 mi",
      "delivery_fee": "$0 delivery fee",
      "dashpass_eligible": false,
      "offers_pickup": false,
      "sponsored": false,
      "logo": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/store/header/cb155fe4-df43-473b-9285-7f93aeb78f21.png",
      "popular_items": [
        {
          "item_id": "44430363064",
          "name": "*Double Crab Legs",
          "description": "In our garlic paprika butter sauce",
          "price": 44.99,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/7e69a49c-8231-47d0-a5b9-dc423431db5b-retina-large.jpg"
        },
        {
          "item_id": "44430363058",
          "name": "*Crab Legs",
          "description": "In our garlic paprika butter sauce",
          "price": 24.99,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/88613102-a538-4ab8-97f5-37fd04879e4d-retina-large.png"
        }
      ],
      "reviews": [
        {
          "author": "Sam M",
          "rating": 5,
          "date": "11/05/26",
          "text": "Love the MINIMUM ORDER 3 OR MORE MINI PIZZAS➡️\nThe mortadella is my fav!! And *Garlic Fries"
        },
        {
          "author": "Phuong Minh B",
          "rating": 2,
          "date": "11/16/26",
          "text": "Taste like nothing. Like the crabs are left soo long in the freezer, all the flavors are gone. And both crabs and fries are too oily"
        }
      ],
      "position": 2
    },
    {
      "store_id": "662393",
      "name": "McDonald's",
      "url": "https://www.doordash.com/store/mcdonalds-san-francisco-662393/",
      "rating": 4.3,
      "review_count": 16064,
      "review_count_display": "16k+",
      "price_level": 1,
      "categories": [
        "American",
        "Fast Food"
      ],
      "city": "San Francisco",
      "address": {
        "full": "345 Bay Shore Blvd, San Francisco CA 94124-1529, United States",
        "street": "345 Bay Shore Blvd",
        "city": "San Francisco",
        "state": "CA",
        "postal_code": "",
        "country": "United States"
      },
      "latitude": 37.742158,
      "longitude": -122.405304,
      "eta_minutes": 43,
      "distance": "3.4 mi",
      "delivery_fee": "$0 delivery fee",
      "dashpass_eligible": false,
      "offers_pickup": false,
      "sponsored": false,
      "logo": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/642045cc-0bd0-4f3c-8e79-d0e13366243d-retina-large.png",
      "popular_items": [
        {
          "item_id": "6570967287",
          "name": "McChicken®",
          "description": "It’s a classic for a reason. Savor the satisfying crunch of our juicy chicken patty, topped with shredded lettuce and just the right amount of creamy mayonnaise, all served on a perfectly toasted bun.",
          "price": 4.34,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/6ee20b1c-954d-459a-b661-6a071f26df3d-retina-large.jpg"
        },
        {
          "item_id": "6570956216",
          "name": "10 pc. Chicken McNuggets®",
          "description": "Tender, juicy Chicken McNuggets with your favorite dipping sauces.",
          "price": 7.13,
          "image": "https://img.cdn4dd.com/cdn-cgi/image/fit=contain,format=auto/https://doordash-static.s3.amazonaws.com/media/photosV2/a7e536f2-3989-4c4c-8299-8d959dad0263-retina-large.jpg"
        }
      ],
      "reviews": [
        {
          "author": "Elle H",
          "rating": 5,
          "date": "07/27/23",
          "text": "I always het quarter pounders just meat, cheese and bread for my dogs now and then as a treat. Looked perfect, meat was so juicy..always perfect..dogs were in heaven, can't beat the price. I get the plain Sunday and Coffee. Honestly their coffee is so good, so much better than Phil'z coffee which is close to my house Or Starbucks. Black and i put Stevia in to sweeten. Delicious and only 80 cents."
        },
        {
          "author": "angelita j",
          "rating": 2,
          "date": "01/09/26",
          "text": "I ordered a LARGE fish fillet meal, including large fries and drink, what I got was definitely not large it was barely medium, and had a ton of tartar sauce. Which means that I paid more for this meal than it cost! Did not appreciate that at all. I ordered it because I actually went through the drive-through just a couple of days ago and ordered the same thing except it was large and it was…"
        }
      ],
      "position": 3
    }
  ],
  "time_taken": 1.91,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "DoorDash Restaurant Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/doordash/restaurants/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "San Francisco, CA"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
