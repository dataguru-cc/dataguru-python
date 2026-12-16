# Redfin Property Details API: Python example

Scrape complete Redfin property details, Redfin Estimate, HOA fees, schools, tax assessment, and price history.

A working Python example for the DataGuru **Redfin Property Details API**, a Redfin scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/redfin-property-details/
- Documentation: https://dataguru.cc/documentation/redfin-property-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Redfin Property Search](../../real-estate/redfin-search/) to find a `property_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `property_url` | string | yes | Redfin home URL or property ID |

## Response

Top-level fields: `target`, `url`, `property_id`, `mls_id`, `title`, `description`, `address`, `listing_price`, `price_per_square_foot`, `redfin_estimate`, `days_on_redfin`, `property_type`, `status`, `specs_and_structural_data`, `amenities_and_features`, `agent_and_broker`, `schools`, `lifestyle_and_scores`, `price_history`, `tax_history`, `primary_photo`, `photos`, `coordinates`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "target": "https://www.redfin.com/TX/Austin/12113-Black-Angus-Dr-78727/home/31929079",
  "url": "https://www.redfin.com/TX/Austin/12113-Black-Angus-Dr-78727/home/31929079",
  "property_id": "31929079",
  "mls_id": "1420399",
  "title": "12113 Black Angus Dr, Austin, TX 78727 | MLS# 1420399 | Redfin",
  "description": "Great House. Great Neighborhood. Exceptional Location. Champions Forest is one of those established North Austin neighborhoods that buyers love discovering. Mature trees, quiet, low-traffic streets, and a genuine neighborhood feel make it easy to forget just how close you are to everything. Conveniently situated between Highway 183 and MoPac, you're just minutes from the restaurants, coffee…",
  "address": {
    "street_address": "12113 Black Angus Dr",
    "city": "Austin",
    "state": "TX",
    "zip_code": "78727",
    "full_address": "12113 Black Angus Dr, Austin, TX 78727",
    "apn": "504456"
  },
  "listing_price": 545000.0,
  "price_per_square_foot": 251.0,
  "redfin_estimate": 546117.19,
  "days_on_redfin": 1.0,
  "property_type": "SingleFamilyResidence",
  "status": "Active",
  "specs_and_structural_data": {
    "bedrooms": 4,
    "bathrooms": 2.5,
    "full_bathrooms": 2,
    "square_footage": 2174,
    "lot_size_sqft": 8912,
    "year_built": 1984,
    "parking": {
      "Features": [
        "Attached",
        "Driveway",
        "Garage",
        "Garage Door Opener",
        "Kitchen Level"
      ],
      "# of Parking (Total)": [
        "4"
      ],
      "# of Covered Spaces": [
        "2"
      ]
    },
    "garage": {
      "features": [
        "Has Garage"
      ],
      "# of Garage Spaces": [
        "2"
      ]
    },
    "heating_and_cooling": {
      "features": [
        "Has Heating"
      ],
      "Cooling": [
        "Central Air",
        "Ceiling Fan(s)",
        "Zoned"
      ],
      "Heating": [
        "Central",
        "Natural Gas",
        "Zoned"
      ]
    },
    "building_information": {
      "Stories": [
        "2"
      ],
      "Year Built Source": [
        "Public Records"
      ],
      "Roof Details": [
        "Composition"
      ],
      "Construction Details": [
        "Brick",
        "Wood Siding"
      ]
    }
  },
  "amenities_and_features": {
    "interior_features": {
      "Window Features": [
        "Double Pane Windows"
      ],
      "Flooring": [
        "Carpet",
        "Tile"
      ],
      "Other Features": [
        "Breakfast Bar",
        "Pantry"
      ]
    },
    "exterior_features": {
      "Exterior Features": [
        "Rain Gutters"
      ],
      "Patio And Porch Features": [
        "Covered",
        "Porch"
      ],
      "Fencing": [
        "Back Yard",
        "Full",
        "Gate",
        "Privacy",
        "Wood"
      ]
    },
    "appliances": {
      "Appliances": [
        "Cooktop",
        "Dryer",
        "Dishwasher",
        "Gas Water Heater",
        "Oven"
      ]
    },
    "utility_information": {
      "Utilities": [
        "Electricity Connected",
        "Fiber Optic Available",
        "Natural Gas Connected",
        "Sewer Connected",
        "Underground Utilities"
      ],
      "Sewer": [
        "Public Sewer"
      ],
      "Water Source": [
        "Public"
      ]
    },
    "community_information": {
      "Community Features": [
        "Internet Access",
        "Park",
        "Sidewalks"
      ]
    }
  },
  "agent_and_broker": {
    "agent_name": "Bradford Folk",
    "broker_name": "Horizon Realty",
    "mls_source": "Unlock MLS",
    "mls_id": "1420399"
  },
  "schools": [
    {
      "name": "Murchison Middle School",
      "rating": 8,
      "rating_display": "8/10",
      "details": "Public 6-8 • Assigned • 4.9mi"
    },
    {
      "name": "Anderson High School",
      "rating": 7,
      "rating_display": "7/10",
      "details": "Public 9-12 • Assigned • 3.3mi"
    }
  ],
  "lifestyle_and_scores": {
    "walk_score": 41.8,
    "bike_score": 51.6,
    "transit_score": 3.0,
    "neighborhood_overview": "Car requiredAlmost all errands need a carSome bikeabilityMinimal bike infrastructureMinimal transitIt is possible to get on a busLow noiseFew nearby noise sourcesLimited accessLimited walkable wellness optionsSome greenerySome trees and parks nearby"
  },
  "price_history": [
    {
      "date": "2026-12-14",
      "event": "Listed",
      "price": 545000,
      "source": "Unlock MLS"
    },
    {
      "date": "1998-03-24",
      "event": "Sold (Public Records)",
      "price": 121000,
      "source": "Public Records"
    },
    {
      "date": "1990-10-29",
      "event": "Sold (Public Records)",
      "price": 85000,
      "source": "Public Records"
    }
  ],
  "tax_history": [
    {
      "year": 2026,
      "land_value": 89717,
      "improvement_value": 384092,
      "taxes_due": 9696.43
    },
    {
      "year": 2025,
      "land_value": 89717,
      "improvement_value": 447819,
      "taxes_due": 11000.59
    },
    {
      "year": 2021,
      "land_value": 94500,
      "improvement_value": 307700,
      "taxes_due": 8754.6
    }
  ],
  "primary_photo": "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_0.jpg",
  "photos": [
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_0.jpg",
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_1_0.jpg",
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_2_0.jpg",
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_3_0.jpg",
    "https://ssl.cdn-redfin.com/photo/92/bigphoto/399/1420399_4_0.jpg"
  ],
  "coordinates": {
    "latitude": 30.4199931,
    "longitude": -97.7302909
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Redfin Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/redfin/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"property_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
- [Trulia Real Estate Search](../../real-estate/trulia-search/) (https://dataguru.cc/apis/trulia-search/)
