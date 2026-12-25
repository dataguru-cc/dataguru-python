# Zoopla Property Details API: Python example

Extract UK property details, price, estimates, features, floorplans, and EPC rating on Zoopla.

A working Python example for the DataGuru **Zoopla Property Details API**, a Zoopla scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/zoopla-property-details/
- Documentation: https://dataguru.cc/documentation/zoopla-property-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/zoopla/property-details`
- Price: $0.0018 per successful request ($1.80 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Zoopla UK Property Search](../../real-estate/zoopla-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Zoopla listing URL or property ID |

## Response

Top-level fields: `target`, `url`, `property_id`, `title`, `property_type`, `description`, `key_features`, `address`, `pricing`, `specs`, `regional_property`, `images`, `floorplans`, `nearest_stations`, `neighbourhood`, `agent`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "target": "https://www.zoopla.co.uk/for-sale/details/74642685/",
  "url": "https://www.zoopla.co.uk/for-sale/details/74642685/",
  "property_id": "74642685",
  "title": "2 bed flat for sale Memorial Close, Heston TW5",
  "property_type": "Flat",
  "description": "No Onward Chain + Approx. 940 Years Lease\n\nSecond Floor Apartment - Circa 670 Sq.Ft\n\nTwo Double Bedrooms (Principle Bedroom with Fitted Wardrobes)\n\nL Shaped Reception Room\n\nWell Proportioned Separate Kitchen\n\nFamily Bathroom\n\nInternal Storage Solutions\n\nGarage in Block + On Street Parking\n\nCommunal Gardens\n\nPart Triple Glazed Windows + Gas Central Heating\n\nOffered to the market with no onward…",
  "key_features": [],
  "address": {
    "display_address": "Memorial Close, Heston TW5",
    "outcode": "TW5",
    "incode": null,
    "latitude": 51.485733,
    "longitude": -0.377725
  },
  "pricing": {
    "amount": 269950,
    "currency": "GBP",
    "display_price": "£269,950",
    "price_qualifier": null,
    "price_per_sqft": "£403/sq. ft"
  },
  "specs": {
    "bedrooms": 2,
    "bathrooms": 1,
    "receptions": 1,
    "floor_area": "670 sq. ft"
  },
  "regional_property": {
    "tenure": "Leasehold (940 years)",
    "lease_years_remaining": 940,
    "council_tax_band": "C",
    "epc_rating": "D",
    "service_charge": "£1,638 per year",
    "ground_rent": "Ask agent"
  },
  "images": [
    "https://lid.zoocdn.com/u/480/360/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg:p",
    "https://lid.zoocdn.com/u/1024/768/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg:p",
    "https://lid.zoocdn.com/u/480/360/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg",
    "https://lid.zoocdn.com/u/1024/768/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg",
    "https://lid.zoocdn.com/u/480/360/1d3b85764519acd5af23cce1a1b4d752d8d09c92.jpg:p"
  ],
  "floorplans": [],
  "nearest_stations": [
    {
      "name": "Hounslow West",
      "distance_miles": 0.9,
      "types": [
        "Train Station"
      ]
    },
    {
      "name": "Hounslow Central",
      "distance_miles": 1.1,
      "types": [
        "Train Station"
      ]
    },
    {
      "name": "Osterley",
      "distance_miles": 1.1,
      "types": [
        "Train Station"
      ]
    }
  ],
  "neighbourhood": {
    "assigned_schools": [
      {
        "name": "Tarbiyyah Secondary School for Boys",
        "distance_miles": 0.11,
        "type": "Independent",
        "phase": "Other independent school",
        "gender": "Boys",
        "rating": "No Rating Available",
        "rating_body": "OFSTED"
      },
      {
        "name": "Tarbiyyah Primary School",
        "distance_miles": 0.11,
        "type": "Independent",
        "phase": "Other independent school",
        "gender": "Mixed",
        "rating": "Good",
        "rating_body": "OFSTED"
      }
    ],
    "shopping_and_markets": [],
    "transport_links": [
      {
        "name": "Hounslow West",
        "distance_miles": 0.9,
        "types": [
          "Train Station"
        ]
      },
      {
        "name": "Hounslow Central",
        "distance_miles": 1.1,
        "types": [
          "Train Station"
        ]
      }
    ]
  },
  "agent": {
    "branch_name": "DBK Estate Agents - Heston",
    "branch_url": "https://www.zoopla.co.uk/find-agents/branch/dbk-estate-agents-heston-heston-30996/",
    "logo_url": "https://st.zoocdn.com/zoopla_static_agent_logo_(628196).png",
    "phone": null
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zoopla Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zoopla/property-details" \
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
