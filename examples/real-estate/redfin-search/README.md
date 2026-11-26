# Redfin Property Search API: Python example

Search homes for sale or rent on Redfin with prices, beds, baths, and property photos.

A working Python example for the DataGuru **Redfin Property Search API**, a Redfin scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/redfin-search/
- Documentation: https://dataguru.cc/documentation/redfin-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/search`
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
| `listing_type` | string | no | Listing type: sale, rent, sold Default: `sale`. |
| `query` | string | yes | City, state, or ZIP, e.g. Austin, TX or 78701 |

## Response

Top-level fields: `query`, `url`, `listing_type`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "url": "https://example.com/...",
  "listing_type": "string",
  "total_results": 0,
  "results": [
    {
      "property_id": "1234567890",
      "url": "https://example.com/...",
      "address": {
        "street_address": "string",
        "city": "string",
        "state": "string",
        "zip_code": "string",
        "full_address": "string"
      },
      "price": "string",
      "price_value": 0.0,
      "property_type": "string",
      "bedrooms": 0,
      "bathrooms": 0.0,
      "square_footage": 0,
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Redfin Property Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/redfin/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Austin"}'
```

## Related APIs

- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
- [Trulia Real Estate Search](../../real-estate/trulia-search/) (https://dataguru.cc/apis/trulia-search/)
