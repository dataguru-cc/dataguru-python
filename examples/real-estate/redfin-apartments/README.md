# Redfin Apartments Search API: Python example

Search apartments and rental listings on Redfin with rent ranges, amenities, and floor plans.

A working Python example for the DataGuru **Redfin Apartments Search API**, a Redfin scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/redfin-apartments/
- Documentation: https://dataguru.cc/documentation/redfin-apartments/
- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/apartments`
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
| `target` | string | yes | City, ZIP, or Redfin apartments URL, e.g. Austin, TX |

## Response

Top-level fields: `target`, `url`, `community_name`, `description`, `address`, `rent_range`, `contact_phone`, `total_floor_plans`, `floor_plans`, `pet_policy`, `amenities`, `primary_photo`, `photos`, `coordinates`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "target": "string",
  "url": "https://example.com/...",
  "community_name": "string",
  "description": "string",
  "address": {
    "street_address": "string",
    "city": "string",
    "state": "string",
    "zip_code": "string",
    "full_address": "string"
  },
  "rent_range": "string",
  "contact_phone": "string",
  "total_floor_plans": 0,
  "floor_plans": [
    {
      "plan_name": "string",
      "url": "https://example.com/...",
      "beds": 0,
      "baths": 0.0,
      "sqft": 0,
      "price": "string",
      "availability": "string",
      "photo": "https://example.com/..."
    }
  ],
  "pet_policy": [
    "string"
  ],
  "amenities": [
    "string"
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
    "endpoint": "Redfin Apartments Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/redfin/apartments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "Austin"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
- [Trulia Real Estate Search](../../real-estate/trulia-search/) (https://dataguru.cc/apis/trulia-search/)
