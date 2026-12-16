# Uber Eats Restaurant Details API: Python example

Get an Uber Eats restaurant from its URL, including cuisines, rating and review count, price level, address and coordinates, phone, opening hours, ordering status, dining modes, photos, the full menu with prices, descriptions and photos, and recent reviews.

A working Python example for the DataGuru **Uber Eats Restaurant Details API**, a Uber Eats scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/ubereats-restaurant-details/
- Documentation: https://dataguru.cc/documentation/ubereats-restaurant-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/ubereats/restaurants/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `restaurant_url` | string | yes | Full Uber Eats store URL (e.g. https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw). |

## Response

Top-level fields: `store_id`, `name`, `url`, `rating`, `review_count`, `review_count_display`, `price_level`, `cuisines`, `chain_name`, `address`, `latitude`, `longitude`, `phone`, `is_open`, `is_orderable`, `status_text`, `hours`, `dining_modes`, `currency`, `image`, `images`, `featured_items`, `menu_item_count`, `menu`, `reviews`, `time_taken`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "store_id": "5271f1c9-2b39-4df5-886f-2bf53cdd23c7",
  "name": "Hinodeya Ramen Union Square",
  "url": "https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw",
  "rating": 4.69,
  "review_count": 3000,
  "review_count_display": "3,000+",
  "price_level": null,
  "cuisines": [
    "Ramen",
    "Japanese",
    "Comfort Food",
    "Alcohol"
  ],
  "chain_name": "hinodeya ramen bar",
  "address": {
    "full": "219 O'Farrell Street, San Francisco, CA 94102",
    "street": "219 O'Farrell Street",
    "city": "San Francisco",
    "state": "CA",
    "postal_code": "94102",
    "country": "US",
    "neighborhood": "union-square-san-francisco-ca"
  },
  "latitude": 37.7864627,
  "longitude": -122.408477,
  "phone": "+1 555-0100",
  "is_open": true,
  "is_orderable": true,
  "status_text": "Opens 10:00 AM",
  "hours": [
    {
      "days": "Sunday - Thursday",
      "periods": [
        {
          "open": "10:00",
          "close": "01:30",
          "title": ""
        }
      ]
    },
    {
      "days": "Friday - Saturday",
      "periods": [
        {
          "open": "10:00",
          "close": "03:30",
          "title": ""
        }
      ]
    }
  ],
  "dining_modes": [
    "DELIVERY",
    "PICKUP"
  ],
  "currency": "USD",
  "image": "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/3d6a90d5a1201fa9b18624b830505f40.jpeg",
  "images": [
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/811141f8f192e16f7ae3ad5ab7d1de57.jpeg",
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/e2547b97411a0fc403ec67ec324fe9e5.jpeg",
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/af9ffb4e8dc417d7a0ead088a326b27b.jpeg",
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/0a6dd7f0d0c3e12d43151296ac7703ef.jpeg",
    "https://tb-static.uber.com/prod/image-proc/processed_images/f84eb55c16caf093616edee940c86b6f/3d6a90d5a1201fa9b18624b830505f40.jpeg"
  ],
  "featured_items": [
    "Hinodeya Ramen (House Ramen)",
    "Spicy Miso Ramen",
    "Crispy Chicken Karaage",
    "Spicy Miso Butter Corn Ramen",
    "Creamy Ramen (Vegan)"
  ],
  "menu_item_count": 61,
  "menu": [
    {
      "name": "Ramen",
      "items": [
        {
          "item_id": "68b86d8a-7b33-50cc-81d6-81b4c0ddbb39",
          "name": "UMAMI Tonkatsu Dashi Ramen",
          "description": "Deep umami dashi and creamy butter blend into a bold, savory broth, topped with crispy Japanese pork cutlet for the perfect balance of richness and texture. Finished with fresh toppings for a truly satisfying bowl.",
          "price": 31.05,
          "price_text": "$31.05",
          "section": "Ramen",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/4b4621d0840843a2fde3f1b6b2273f22/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": true
        },
        {
          "item_id": "5c7b854c-9904-5b4e-b36e-a549929f5599",
          "name": "Chicken UMAMI Ramen",
          "description": "A light yet rich soy sauce ramen made with carefully selected clear chicken broth and Hinodeya’s secret soup stock recipe handed down for four generations\nWheat noodles, Chashu chicken, Menma (bamboo shoots), Ajitsuke tamago (marinated soft-boiled egg), Nori seaweed, Baby spinach, Green onion, Shiitake Mushroom, Sesame seeds, Chili strings",
          "price": 28.75,
          "price_text": "$28.75",
          "section": "Ramen",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/28e659759cfb051d239d51fb871b78af/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": true
        }
      ]
    },
    {
      "name": "Appetizer",
      "items": [
        {
          "item_id": "5b2bc632-f73c-5eb3-830a-3bfead53cf59",
          "name": "Spicy Tonkatsu",
          "description": "Japanese Style Pork Cutlet Topped served w/ Okonomi sauce & Spicy Mayonnaise",
          "price": 14.95,
          "price_text": "$14.95",
          "section": "Appetizer",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/ea0aad1f08b91e8a63262b169fc42384/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": true
        },
        {
          "item_id": "1f546577-51ed-5b5b-8d4c-36429d56b439",
          "name": "Crispy Chicken Karaage",
          "description": "Japanese style savory fried chicken with black pepper. Served with matcha salt.",
          "price": 12.65,
          "price_text": "$12.65",
          "section": "Appetizer",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/e4ee596fff32f13421a6aa9193843e3a/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": false
        }
      ]
    },
    {
      "name": "Extra",
      "items": [
        {
          "item_id": "1fb7845d-6a67-5588-b9bc-4e8b30fa8657",
          "name": "Tabera (Grande)",
          "description": "16 ounce container filled to the rim with your favorite fried garlic and onion condiment with chili oil!!",
          "price": 11.5,
          "price_text": "$11.50",
          "section": "Extra",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/8df9d21e11bb558643ecc3e5ed5ccf88/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": false
        },
        {
          "item_id": "d1a9d344-3954-5621-93d8-dd329a1183e0",
          "name": "Chashu Chicken (3 pcs)",
          "description": "3 pieces of sous vide chicken breast. Gluten-free.",
          "price": 6.9,
          "price_text": "$6.90",
          "section": "Extra",
          "image": "https://tb-static.uber.com/prod/image-proc/processed_images/5aaf1c1c48c601daef96438bd0a5802a/c67fc65e9b4e16a553eb7574fba090f1.jpeg",
          "sold_out": false,
          "available": true,
          "has_options": false
        }
      ]
    }
  ],
  "reviews": [
    {
      "author": "Ansh P.",
      "date": "2023-10-07",
      "text": "High quality Ramen. I maxed the spice level to 10 and it was very hot but still very flavorful. Excellent add on options at a reasonable price. I went with extra Chashu, Green Onions, Shiitake mushrooms and Kale which complemented each other and the base broth and noodles very well."
    },
    {
      "author": "Ashley F.",
      "date": "2026-10-19",
      "text": "Wow fantastic packaging for delivery. I actually got to enjoy my entire soup! (which is sadly not always the case for delivery). They even wrapped my soda in a napkin so the soup didn’t make it warm. Now this is phenomenal service!"
    },
    {
      "author": "Kaitlyn J.",
      "date": "2024-07-14",
      "text": "Utensils weren’t in the bag but other than that it was wonderful! I love that the ingredients of the ramen were separated so the noodles weren’t soggy after arrival."
    }
  ],
  "time_taken": 1.4,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Uber Eats Restaurant Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ubereats/restaurants/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"restaurant_url": "https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
