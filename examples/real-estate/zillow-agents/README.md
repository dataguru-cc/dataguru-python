# Zillow Real Estate Agents API: Python example

Search top real estate agents and brokers on Zillow with ratings and recent sales.

A working Python example for the DataGuru **Zillow Real Estate Agents API**, a Zillow scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/zillow-agents/
- Documentation: https://dataguru.cc/documentation/zillow-agents/
- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/agents`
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
| `target` | string | yes | City, State, or ZIP code, e.g. Austin, TX |

## Response

Top-level fields: `url`, `title`, `description`, `profile_photo`, `name`, `email`, `phone`, `cell_phone`, `office_phone`, `broker_phone`, `business_name`, `rating`, `review_count`, `is_top_agent`, `address`, `service_areas`, `licenses`, `specialties`, `languages`, `website`, `about_me`, `query`, `total_agents`, `agents`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://example.com/...",
  "title": "string",
  "description": "string",
  "profile_photo": "https://example.com/...",
  "name": "string",
  "email": "user@example.com",
  "phone": "string",
  "cell_phone": "string",
  "office_phone": "string",
  "broker_phone": "string",
  "business_name": "string",
  "rating": 0.0,
  "review_count": 0,
  "is_top_agent": false,
  "address": {
    "street": "string",
    "city": "string",
    "state": "string",
    "zipcode": "string"
  },
  "service_areas": [
    "string"
  ],
  "licenses": [
    "string"
  ],
  "specialties": [
    "string"
  ],
  "languages": [
    "string"
  ],
  "website": "string",
  "about_me": "string",
  "query": "string",
  "total_agents": 0,
  "agents": [
    {}
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zillow Real Estate Agents",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zillow/agents" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "Austin, TX"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
