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
  "url": "https://example.com/...",
  "title": "string",
  "description": "string",
  "primary_photo": "https://example.com/...",
  "zpid": "1234567890",
  "price": 0.0,
  "zestimate": 0.0,
  "rent_zestimate": 0.0,
  "bedrooms": 0.0,
  "bathrooms": 0.0,
  "living_area_sqft": 0.0,
  "year_built": 0.0,
  "home_type": "string",
  "home_status": "string",
  "days_on_zillow": 0.0,
  "address": {
    "street": "string",
    "city": "string",
    "state": "string",
    "zipcode": "string"
  },
  "latitude": 0.0,
  "longitude": 0.0,
  "photos": [
    "https://example.com/..."
  ],
  "price_history": [
    "string"
  ],
  "tax_history": [
    "string"
  ],
  "schools_and_neighborhood": {
    "neighborhood": "string",
    "assigned_schools": [
      {
        "level": "string",
        "name": "string",
        "grades": "string",
        "distance_miles": 0.0,
        "greatschools_rating": 0.0
      }
    ],
    "shopping_centers": [
      {
        "name": "string",
        "distance": "string",
        "drive_time": "string"
      }
    ],
    "walk_score": 0.0,
    "transit_score": 0.0,
    "bike_score": 0.0,
    "flood_hazard_score": "string"
  },
  "schools": [
    "string"
  ],
  "neighborhood": "string",
  "shopping_centers": [
    "string"
  ],
  "hoa_fee": 0.0,
  "lot_size": "string",
  "heating": [
    "string"
  ],
  "cooling": [
    "string"
  ],
  "parking": [
    "string"
  ],
  "agent": {
    "name": "string",
    "phone": "string",
    "email": "user@example.com",
    "broker_name": "string",
    "broker_phone": "string",
    "mls_id": "1234567890",
    "mls_name": "string"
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
