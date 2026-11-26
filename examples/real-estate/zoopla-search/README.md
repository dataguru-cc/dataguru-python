# Zoopla UK Property Search API: Python example

Search residential properties for sale or to rent across the UK on Zoopla.

A working Python example for the DataGuru **Zoopla UK Property Search API**, a Zoopla scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/zoopla-search/
- Documentation: https://dataguru.cc/documentation/zoopla-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/zoopla/search`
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
| `listing_type` | string | no | Listing type: sale, rent Default: `sale`. |
| `page` | integer | no | Page number Default: `1`. |
| `query` | string | yes | UK town, city, or postcode, e.g. London, Manchester |

## Response

Top-level fields: `query`, `url`, `listing_type`, `total_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "url": "https://example.com/...",
  "listing_type": "sale",
  "total_results": 0,
  "results": [
    {
      "property_id": "1234567890",
      "url": "https://example.com/...",
      "price": {
        "amount": 0.0,
        "currency": "USD",
        "display_price": "string",
        "price_qualifier": "string"
      },
      "bedrooms": 0,
      "bathrooms": 0,
      "receptions": 0,
      "property_type": "string",
      "address": "string",
      "summary": "string",
      "main_image": "string",
      "agent": {
        "branch_name": "string",
        "logo_url": "https://example.com/..."
      },
      "added_or_reduced": "string"
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zoopla UK Property Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zoopla/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "London"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
