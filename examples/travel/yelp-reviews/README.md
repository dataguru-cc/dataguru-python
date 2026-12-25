# Yelp Reviews & Owner Replies API: Python example

Extract Yelp user reviews, ratings, dates, reviewer stats, review highlights, and business owner replies.

A working Python example for the DataGuru **Yelp Reviews & Owner Replies API**, a Yelp scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/yelp-reviews/
- Documentation: https://dataguru.cc/documentation/yelp-reviews/
- Endpoint: `POST https://api.dataguru.cc/api/v1/yelp/reviews`
- Price: $0.0038 per successful request ($3.80 per 1,000). New accounts get $1.00 of free credit.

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
| `geolocation` | string | no | Two-letter country code the page is fetched from (default US) |
| `sort_by` | string | no | Sort order, relevance_desc (default), date_desc, date_asc, rating_desc, rating_asc or elites_desc |
| `start` | integer | no | Offset of the first review, in steps of 10 (0, 10, 20, ...) Default: `0`. |
| `target` | string | yes | Yelp business slug or business URL (e.g. sightglass-coffee-san-francisco-7). A not_recommended_reviews URL returns Yelp's filtered reviews instead |

## Response

Top-level fields: `business_name`, `business_slug`, `url`, `start`, `total_reviews_scraped`, `reviews`, `review_highlights`, `review_type`, `sort_by`, `total_reviews`, `has_more`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "business_name": "Sightglass Coffee",
  "business_slug": "sightglass-coffee-san-francisco-7",
  "url": "https://www.yelp.com/biz/sightglass-coffee-san-francisco-7",
  "review_type": "recommended",
  "sort_by": "relevance_desc",
  "start": 0,
  "total_reviews": 2239,
  "has_more": true,
  "total_reviews_scraped": 10,
  "reviews": [
    {
      "review_id": "cM3ax1HqQ6Ph_ekXQkrSww",
      "reviewer_name": "Siri B.",
      "reviewer_location": "Santa Clara, CA",
      "reviewer_stats": {
        "friends": 65,
        "reviews": 44,
        "photos": 144
      },
      "rating": 5.0,
      "date": "2026-11-30",
      "text": "I've finally visited Sightglass and as it shows in the great rating this place has, it matches with my experience seamlessly! I loved the rustic, raw, retro ambiance this branch of Sightglass has. The place is vast and somehow even the clutter/inventory blends in so well in the ambiance...\nThere's plenty of seating upstairs and some seating downstairs too. This coffee shop is perfect for working…",
      "photos": [
        "https://s3-media0.fl.yelpcdn.com/bphoto/Ml_Zf5TS3GAWI2Pr2WR3HA/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/koDbYnT10vOG02WwV4D1rQ/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/5B8NEjuSqAyxJiUt9Y8dTQ/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/vzBFdQHT2EJF2FuiB4tIdg/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/FuNlDJlpS48d0xQuNSVAKQ/o.jpg"
      ],
      "owner_reply": null
    },
    {
      "review_id": "eKWWQ8_ONRIZ9n1HEMbAeg",
      "reviewer_name": "Michelle F.",
      "reviewer_location": "San Rafael, CA",
      "reviewer_stats": {
        "friends": 150,
        "reviews": 1861,
        "photos": 4862
      },
      "rating": 5.0,
      "date": "2026-12-14",
      "text": "The ambiance reminds me of an old warehouse. Very trendy, yet classic. Literally the best coffee in the entire Bay Area in my opinion. Whenever I'm in the area I make sure to stop by here for a good cuppa. This place made me understand why people drink coffee black. You can literally taste the flavor notes in each of their coffees. No additives suck as sugar or cream needed. I always go for their…",
      "photos": [
        "https://s3-media0.fl.yelpcdn.com/bphoto/0JNOFOjqzDeESafOwelNCQ/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/jhlHPjqXH07cS0vbKkov1A/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/1uE6XZX99n2dTtDAdAYDKA/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/RrSjMY8Niwi2qBX1MD79CA/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/ye5ndSFZXHWYlemVWiozAA/o.jpg"
      ],
      "owner_reply": null
    },
    {
      "review_id": "lJz3aUhdaLyJlwfpDWmupw",
      "reviewer_name": "Alexander G.",
      "reviewer_location": "Honolulu, HI",
      "reviewer_stats": {
        "friends": 865,
        "reviews": 1647,
        "photos": 9960
      },
      "rating": 5.0,
      "date": "2026-08-10",
      "text": "On a recent visit to San Francisco, I wanted to start off the trip right with great coffee shortly after arrival. Thanks to a friend, Sightglass came highly recommended. We chose this large city location thanks to easy parking and a convenient stop on our drive.\n\nIt was a beautiful morning, which was easy to enjoy thanks to the high ceilings, big glass windows, and open main door. The first floor…",
      "photos": [
        "https://s3-media0.fl.yelpcdn.com/bphoto/BZM9A8iS1AhaCmdvY8Oqag/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/NBc9b5TOdxJaexoG5ZZKkA/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/z6tUR2yqFLko2fbQB-hbnw/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/sXafX891jHdsEGLQ4rS4Ww/o.jpg",
        "https://s3-media0.fl.yelpcdn.com/bphoto/bp9UadjlpHnHuqr2TwSWOQ/o.jpg"
      ],
      "owner_reply": null
    }
  ],
  "review_highlights": [
    {
      "topic": "vanilla_cold_brew",
      "mention_count": 38,
      "author": "Sonya L.",
      "snippet": "I ordered the vanilla cold brew and it was probably one of the best cold brews I've had in the city."
    },
    {
      "topic": "affogato_bar",
      "mention_count": 31,
      "author": "Richie T.",
      "snippet": "And they had an affogato bar set up on the mezzanine this weekend, which is an awesome addition."
    },
    {
      "topic": "four_barrel",
      "mention_count": 36,
      "author": "Camelia N.",
      "snippet": "Sightglass isn't necessarily any better than Ritual, Four Barrel, or Blue Bottle, but it's not any worse, either."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yelp Reviews & Owner Replies",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yelp/reviews" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "sightglass-coffee-san-francisco-7"}'
```

## Related APIs

- [Booking.com Hotel Search](../../travel/booking-hotel-search/) (https://dataguru.cc/apis/booking-hotel-search/)
- [Booking.com Hotel Details](../../travel/booking-hotel-details/) (https://dataguru.cc/apis/booking-hotel-details/)
- [Expedia Hotel Search](../../travel/expedia-hotel-search/) (https://dataguru.cc/apis/expedia-hotel-search/)
- [Expedia Hotel Details](../../travel/expedia-hotel-details/) (https://dataguru.cc/apis/expedia-hotel-details/)
- [TripAdvisor Attraction Search](../../travel/tripadvisor-attraction-search/) (https://dataguru.cc/apis/tripadvisor-attraction-search/)
- [TripAdvisor Attraction Details](../../travel/tripadvisor-attraction-details/) (https://dataguru.cc/apis/tripadvisor-attraction-details/)
