# Trulia Property Details API: Python example

Extract home details, price, beds, baths, local crime stats, schools, and neighborhood reviews from Trulia.

A working Python example for the DataGuru **Trulia Property Details API**, a Trulia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/trulia-property-details/
- Documentation: https://dataguru.cc/documentation/trulia-property-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Trulia Real Estate Search](../../real-estate/trulia-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Trulia property URL or address slug |

## Response

Top-level fields: `url`, `title`, `description`, `primary_photo`, `zpid`, `price`, `zestimate`, `rent_zestimate`, `bedrooms`, `bathrooms`, `living_area_sqft`, `year_built`, `home_type`, `home_status`, `days_on_zillow`, `address`, `latitude`, `longitude`, `photos`, `price_history`, `tax_history`, `schools_and_neighborhood`, `schools`, `neighborhood`, `shopping_centers`, `hoa_fee`, `lot_size`, `heating`, `cooling`, `parking`, `agent`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://www.trulia.com/home/2016-dinsdale-ln-austin-tx-78741-145654947",
  "title": "2016 Dinsdale Ln, Austin, TX 78741 | MLS# 3500356 | Trulia",
  "description": "2016 Dinsdale Ln, Austin, TX 78741 is a 1,704 sqft, 2 bed, 2 bath Condo listed for $389,000. Modern 2-story detached condo in the gated Edgewick community just minutes from Downtown Austin, Lady Bird Lake, and South Congress!...",
  "primary_photo": "https://www.trulia.com/pictures/thumbs_6/zillowstatic/fp/fc1c6fd07f2d7444b78c9ff0026a96fb-full.jpg",
  "zpid": "145654947",
  "price": 389000,
  "zestimate": 381600,
  "rent_zestimate": 2457,
  "bedrooms": 2,
  "bathrooms": 2,
  "living_area_sqft": 1704,
  "year_built": 2016,
  "home_type": "CONDO",
  "home_status": "FOR_SALE",
  "days_on_zillow": 0,
  "address": {
    "street": "2016 Dinsdale Ln",
    "city": "Austin",
    "state": "TX",
    "zipcode": "78741"
  },
  "latitude": 30.22595977783203,
  "longitude": -97.73858642578125,
  "photos": [
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/fc1c6fd07f2d7444b78c9ff0026a96fb-full.jpg",
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/f4f9da9edc64ae66d4b2b7243c6ddb5e-full.jpg",
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/0b9914d0405b6d4697bf183b67cf18e0-full.jpg",
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/e426b4e0547f3128ce67d3e9399be3a4-full.jpg",
    "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/8b68a3a147c688c1c39f7f4384b4bbbb-full.jpg"
  ],
  "price_history": [
    {
      "__typename": "HOME_PriceHistoryChangeEvent",
      "date": "2025-07-11T00:00:00+00:00",
      "formattedDate": "Jul 11, 2025",
      "event": "PriceChange",
      "source": "Zillow Rentals",
      "mlsLogo": null,
      "price": {
        "price": 2800,
        "formattedPrice": "$2,800",
        "formattedPriceAbb": "$2.8K",
        "__typename": "HOME_SinglePrice"
      },
      "priceChange": {
        "priceChangeValue": {
          "formattedPrice": "$100",
          "__typename": "HOME_SinglePrice"
        },
        "priceChangePercent": -0.034482758620689655,
        "formattedPriceChangePercent": "3%",
        "priceChangeDirection": "DOWN",
        "__typename": "HOME_PriceChange"
      },
      "attributes": []
    },
    {
      "__typename": "HOME_PriceHistoryChangeEvent",
      "date": "2025-06-05T00:00:00+00:00",
      "formattedDate": "Jun 5, 2025",
      "event": "PriceChange",
      "source": "Unlock MLS #6135270",
      "mlsLogo": null,
      "price": {
        "price": 399999,
        "formattedPrice": "$399,999",
        "formattedPriceAbb": "$400K",
        "__typename": "HOME_SinglePrice"
      },
      "priceChange": {
        "priceChangeValue": {
          "formattedPrice": "$20,001",
          "__typename": "HOME_SinglePrice"
        },
        "priceChangePercent": -0.04762142857142857,
        "formattedPriceChangePercent": "5%",
        "priceChangeDirection": "DOWN",
        "__typename": "HOME_PriceChange"
      },
      "attributes": []
    },
    {
      "__typename": "HOME_PriceHistoryChangeEvent",
      "date": "2025-01-18T00:00:00+00:00",
      "formattedDate": "Jan 18, 2025",
      "event": "PriceChange",
      "source": "Unlock MLS #6135270",
      "mlsLogo": null,
      "price": {
        "price": 399999,
        "formattedPrice": "$399,999",
        "formattedPriceAbb": "$400K",
        "__typename": "HOME_SinglePrice"
      },
      "priceChange": {
        "priceChangeValue": {
          "formattedPrice": "$30,001",
          "__typename": "HOME_SinglePrice"
        },
        "priceChangePercent": -0.06976976744186046,
        "formattedPriceChangePercent": "7%",
        "priceChangeDirection": "DOWN",
        "__typename": "HOME_PriceChange"
      },
      "attributes": []
    }
  ],
  "tax_history": [
    {
      "year": 2025,
      "taxValue": {
        "formattedPrice": "$6,961",
        "__typename": "HOME_SinglePrice"
      },
      "totalAssessment": {
        "formattedPrice": "$340,124",
        "__typename": "HOME_SinglePrice"
      },
      "taxChangeValue": null,
      "changeValue": null,
      "__typename": "HOME_Assessments"
    }
  ],
  "schools_and_neighborhood": {
    "neighborhood": "Parker Lane",
    "assigned_schools": [
      {
        "level": "Middle",
        "name": "Fulmore Middle School",
        "grades": "",
        "distance_miles": "19.2 miles",
        "greatschools_rating": 4
      },
      {
        "level": "Elementary",
        "name": "Linder Elementary School",
        "grades": "",
        "distance_miles": "0.1 miles",
        "greatschools_rating": 2
      }
    ],
    "shopping_centers": [
      {
        "name": "Shopping center (Austin)",
        "distance": "10.7 miles",
        "drive_time": "24 min drive"
      },
      {
        "name": "Twin Oaks Shopping Center (Austin)",
        "distance": "1.2 miles",
        "drive_time": "3 min drive"
      }
    ],
    "walk_score": null,
    "transit_score": null,
    "bike_score": null,
    "flood_hazard_score": null
  },
  "schools": [
    {
      "level": "Middle",
      "name": "Fulmore Middle School",
      "grades": "",
      "distance_miles": "19.2 miles",
      "greatschools_rating": 4
    },
    {
      "level": "Elementary",
      "name": "Linder Elementary School",
      "grades": "",
      "distance_miles": "0.1 miles",
      "greatschools_rating": 2
    },
    {
      "level": "High",
      "name": "Travis High School",
      "grades": "",
      "distance_miles": "15.5 miles",
      "greatschools_rating": 1
    }
  ],
  "neighborhood": "Parker Lane",
  "shopping_centers": [
    {
      "name": "Shopping center (Austin)",
      "distance": "10.7 miles",
      "drive_time": "24 min drive"
    },
    {
      "name": "Twin Oaks Shopping Center (Austin)",
      "distance": "1.2 miles",
      "drive_time": "3 min drive"
    },
    {
      "name": "Brodie Oaks Shopping Center (Austin)",
      "distance": "3.4 miles",
      "drive_time": "7 min drive"
    }
  ],
  "hoa_fee": "$400/Monthly",
  "lot_size": "1,176 sq ft",
  "heating": [
    "Central",
    "Natural Gas"
  ],
  "cooling": [
    "Central Air"
  ],
  "parking": [
    "Garage spaces: 1",
    "Covered spaces: 1",
    "Parking spaces: 1",
    "Assigned"
  ],
  "agent": {
    "name": "Nicholas Bludau",
    "phone": "+1 555-0100",
    "email": "",
    "broker_name": "Austin Marketing + Development",
    "broker_phone": "+1 555-0100",
    "mls_id": "3500356",
    "mls_name": "Unlock MLS"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Trulia Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trulia/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
