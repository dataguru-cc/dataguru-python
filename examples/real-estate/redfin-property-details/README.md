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
  "target": "string",
  "url": "https://example.com/...",
  "property_id": "1234567890",
  "mls_id": "1234567890",
  "title": "string",
  "description": "string",
  "address": {
    "street_address": "string",
    "city": "string",
    "state": "string",
    "zip_code": "string",
    "full_address": "string",
    "apn": "string"
  },
  "listing_price": 0.0,
  "price_per_square_foot": 0.0,
  "redfin_estimate": 0.0,
  "days_on_redfin": 0.0,
  "property_type": "string",
  "status": "string",
  "specs_and_structural_data": {
    "bedrooms": 0,
    "bathrooms": 0.0,
    "full_bathrooms": 0,
    "square_footage": 0,
    "lot_size_sqft": 0,
    "year_built": 0,
    "parking": {},
    "garage": {},
    "heating_and_cooling": {},
    "building_information": {}
  },
  "amenities_and_features": {
    "interior_features": {},
    "exterior_features": {},
    "appliances": {},
    "utility_information": {},
    "community_information": {}
  },
  "agent_and_broker": {
    "agent_name": "string",
    "broker_name": "string",
    "mls_source": "string",
    "mls_id": "1234567890"
  },
  "schools": [
    {
      "name": "string",
      "rating": 0,
      "rating_display": "string",
      "details": "string"
    }
  ],
  "lifestyle_and_scores": {
    "walk_score": 0.0,
    "bike_score": 0.0,
    "transit_score": 0.0,
    "neighborhood_overview": "string"
  },
  "price_history": [
    {
      "date": "2026-01-01T12:00:00Z",
      "event": "string",
      "price": 0.0,
      "source": "string"
    }
  ],
  "tax_history": [
    {
      "year": 0,
      "land_value": 0.0,
      "improvement_value": 0.0,
      "taxes_due": 0.0
    }
  ],
  "primary_photo": "https://example.com/...",
  "photos": [
    "https://example.com/..."
  ],
  "coordinates": {
    "latitude": 0.0,
    "longitude": 0.0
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
