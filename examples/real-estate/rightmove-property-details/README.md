# Rightmove Property Details API: Python example

Extract property details, price, tenure, council tax band, EPC rating, agent info, and floorplans on Rightmove.

A working Python example for the DataGuru **Rightmove Property Details API**, a Rightmove scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/rightmove-property-details/
- Documentation: https://dataguru.cc/documentation/rightmove-property-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
  "target": "string",
  "url": "https://example.com/...",
  "property_id": "1234567890",
  "title": "string",
  "property_type": "string",
  "description": "string",
  "key_features": [
    "string"
  ],
  "address": {
    "display_address": "string",
    "outcode": "string",
    "incode": "string",
    "uk_country": "string",
    "latitude": 0.0,
    "longitude": 0.0
  },
  "pricing": {
    "amount": 0.0,
    "currency": "GBP",
    "display_price": "string",
    "price_qualifier": "string",
    "price_per_sqft": 0.0
  },
  "specs": {
    "bedrooms": 0,
    "bathrooms": 0,
    "key_features": [
      "string"
    ]
  },
  "images": [
    {
      "url": "https://example.com/...",
      "caption": "string"
    }
  ],
  "floorplans": [
    {
      "url": "https://example.com/...",
      "caption": "string"
    }
  ],
  "nearest_stations": [
    {
      "name": "string",
      "distance_miles": 0.0,
      "types": [
        "string"
      ]
    }
  ],
  "agent": {
    "company_name": "string",
    "branch_name": "string",
    "phone": "string",
    "display_address": "string"
  },
  "virtual_tours": [
    {
      "url": "https://example.com/...",
      "caption": "string"
    }
  ],
  "epc_graphs": [
    {
      "url": "https://example.com/...",
      "caption": "string"
    }
  ],
  "listing_history": "string",
  "neighbourhood": {
    "assigned_schools": [
      {
        "name": "string",
        "distance_miles": 0.0,
        "type": "string",
        "phase": "string",
        "gender": "string",
        "rating": "string",
        "rating_body": "string"
      }
    ],
    "shopping_and_markets": [
      "string"
    ],
    "transport_links": [
      {
        "name": "string",
        "distance_miles": 0.0,
        "types": [
          "string"
        ]
      }
    ]
  },
  "regional_property": {
    "tenure": "string",
    "years_remaining": 0,
    "council_tax_band": "string",
    "annual_ground_rent": 0.0,
    "annual_service_charge": 0.0
  },
  "error": "string",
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
