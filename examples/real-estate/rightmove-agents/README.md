# Rightmove Estate Agents API: Python example

Directory of estate agents and letting branches in a UK location on Rightmove.

A working Python example for the DataGuru **Rightmove Estate Agents API**, a Rightmove scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/rightmove-agents/
- Documentation: https://dataguru.cc/documentation/rightmove-agents/
- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/agents`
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
| `location` | string | yes | UK town or postcode, e.g. Manchester |

## Response

Top-level fields: `query`, `location_name`, `url`, `page`, `total_pages`, `total_agents`, `agents`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "location_name": "string",
  "url": "https://example.com/...",
  "page": 0,
  "total_pages": 0,
  "total_agents": 0,
  "agents": [
    {
      "branch_id": "1234567890",
      "agent_name": "string",
      "company_name": "string",
      "branch_name": "string",
      "url": "https://example.com/...",
      "address": "string",
      "services": [
        "string"
      ],
      "logo_url": "https://example.com/...",
      "description": "string",
      "contact_url": "https://example.com/..."
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Rightmove Estate Agents",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/rightmove/agents" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "Manchester"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Trulia Real Estate Search](../../real-estate/trulia-search/) (https://dataguru.cc/apis/trulia-search/)
