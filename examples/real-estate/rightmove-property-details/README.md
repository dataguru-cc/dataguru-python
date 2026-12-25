# Rightmove Property Details API: Python example

Extract property details, price, tenure, council tax band, EPC rating, agent info, and floorplans on Rightmove.

A working Python example for the DataGuru **Rightmove Property Details API**, a Rightmove scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/rightmove-property-details/
- Documentation: https://dataguru.cc/documentation/rightmove-property-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/property-details`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Rightmove UK Property Search](../../real-estate/rightmove-search/) to find a `target`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Rightmove property URL or property ID |

## Response

Top-level fields: `target`, `url`, `property_id`, `title`, `property_type`, `description`, `key_features`, `address`, `pricing`, `specs`, `images`, `floorplans`, `nearest_stations`, `agent`, `virtual_tours`, `epc_graphs`, `listing_history`, `neighbourhood`, `regional_property`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "target": "https://www.rightmove.co.uk/properties/93328365#/?channel=RES_BUY",
  "url": "https://www.rightmove.co.uk/properties/93328365#/?channel=RES_BUY",
  "property_id": "93328365",
  "title": "5 bedroom penthouse",
  "property_type": "Penthouse",
  "description": "*Over 5500 SQFT of internal space!* Outstanding penthouse apartment in the iconic Axis Tower development.\nDescriptionSavills are proud to present this exceptional penthouse apartment within the iconic Axis Tower development.Extending to approximately 5,555 sq ft, this remarkable residence is among the largest apartments in Manchester city centre, offering an exceptional level of living and…",
  "address": {
    "display_address": "Axis Tower, 9 Whitworth Street West, Manchester, Greater Manchester, M1",
    "outcode": "M1",
    "incode": "5JB",
    "uk_country": "England",
    "latitude": 53.474345,
    "longitude": -2.248392
  },
  "pricing": {
    "amount": 3250000.0,
    "currency": "GBP",
    "display_price": "£3,250,000",
    "price_qualifier": "Guide Price",
    "price_per_sqft": 585.06
  },
  "specs": {
    "bedrooms": 5,
    "bathrooms": 5,
    "key_features": [
      "Exceptional views of the city centre skyline",
      "Right to park for three parking spaces",
      "On-site concierge",
      "High spec/finish throughout",
      "Over 5500 sqft of living space"
    ]
  },
  "key_features": [
    "Exceptional views of the city centre skyline",
    "Right to park for three parking spaces",
    "On-site concierge",
    "High spec/finish throughout",
    "Over 5500 sqft of living space"
  ],
  "images": [
    {
      "url": "https://media.rightmove.co.uk/property-photo/adf0bdffc/93328365/adf0bdffcfb8ec75817eb47d31d69a22.jpeg",
      "caption": "External"
    },
    {
      "url": "https://media.rightmove.co.uk/property-photo/a0e5afee2/93328365/a0e5afee2c290b7e8f29f5efdc78f602.jpeg",
      "caption": "Living Area"
    },
    {
      "url": "https://media.rightmove.co.uk/property-photo/b0951d072/93328365/b0951d0723176807a0ca0f6af327a40a.jpeg",
      "caption": "Living Area"
    }
  ],
  "floorplans": [
    {
      "url": "https://media.rightmove.co.uk/property-floorplan/698b5c861/93328365/698b5c861cfe3e223a103cfd90a59acf.jpeg",
      "caption": "Floorplan"
    }
  ],
  "virtual_tours": [],
  "epc_graphs": [
    {
      "url": "https://media.rightmove.co.uk/property-epc/e2f628ad9/93328365/e2f628ad976ebc33ec7d468fa7d9cb63.png",
      "caption": "EPC Rating Graph"
    }
  ],
  "nearest_stations": [
    {
      "name": "Deansgate Station",
      "distance_miles": 0.10069209011135608,
      "types": [
        "NATIONAL_TRAIN"
      ]
    },
    {
      "name": "Manchester Deansgate-Castlefield Tram Stop",
      "distance_miles": 0.2252823316578511,
      "types": [
        "TRAM"
      ]
    },
    {
      "name": "Manchester Oxford Road Station",
      "distance_miles": 0.25664031150417954,
      "types": [
        "NATIONAL_TRAIN"
      ]
    }
  ],
  "neighbourhood": {
    "assigned_schools": [
      {
        "name": "St Philip's Church of England Primary School",
        "distance_miles": 0.4,
        "type": "State",
        "phase": "Voluntary aided school",
        "gender": "Mixed",
        "rating": "Good",
        "rating_body": "UNKNOWN"
      },
      {
        "name": "Crown Street Primary School",
        "distance_miles": 0.34,
        "type": "State",
        "phase": "Free schools",
        "gender": "Mixed",
        "rating": "No Rating Available",
        "rating_body": "UNKNOWN"
      }
    ],
    "shopping_and_markets": [
      "Exceptional views of the city centre skyline",
      "Right to park for three parking spaces",
      "The scale of the accommodation, combined with a well-considered layout and high quality finishes, creates a home rarely available within the city centre market"
    ],
    "transport_links": [
      {
        "name": "Deansgate Station",
        "distance_miles": 0.10069209011135608,
        "types": [
          "NATIONAL_TRAIN"
        ]
      },
      {
        "name": "Manchester Deansgate-Castlefield Tram Stop",
        "distance_miles": 0.2252823316578511,
        "types": [
          "TRAM"
        ]
      }
    ]
  },
  "agent": {
    "company_name": "Savills",
    "branch_name": "Savills, Manchester",
    "phone": "+1 555-0100",
    "display_address": "50 Bridge Street, Manchester,\r\nM3 3BW"
  },
  "listing_history": "Added on 18/09/2026",
  "regional_property": {
    "tenure": "Leasehold",
    "years_remaining": 117,
    "council_tax_band": "H",
    "annual_ground_rent": 3202,
    "annual_service_charge": 29857.6
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Rightmove Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/rightmove/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
- [Trulia Real Estate Search](../../real-estate/trulia-search/) (https://dataguru.cc/apis/trulia-search/)
