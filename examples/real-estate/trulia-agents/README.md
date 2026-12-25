# Trulia Real Estate Agents API: Python example

Directory of local real estate agents on Trulia with ratings and past sales.

A working Python example for the DataGuru **Trulia Real Estate Agents API**, a Trulia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/trulia-agents/
- Documentation: https://dataguru.cc/documentation/trulia-agents/
- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/agents`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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

Top-level fields: `target`, `url`, `total_agents`, `agents`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "target": "Austin, TX",
  "url": "https://www.trulia.com/for_sale/Austin,TX/",
  "total_agents": 3,
  "agents": [
    {
      "agent_name": "Nicholas Bludau",
      "broker_name": "Austin Marketing + Development",
      "phone": "+1 555-0100",
      "listing_address": "2016 Dinsdale Ln",
      "listing_price": "$389,000",
      "listing_url": "https://www.trulia.com/home/2016-dinsdale-ln-austin-tx-78741-145654947"
    },
    {
      "agent_name": "Gary DePinto",
      "broker_name": "Metro 512 Realty",
      "phone": "+1 555-0100",
      "listing_address": "10204A Oak Grove Cir",
      "listing_price": "$599,999",
      "listing_url": "https://www.trulia.com/home/10204a-oak-grove-cir-austin-tx-78736-467093038"
    },
    {
      "agent_name": "Darsh Parikh",
      "broker_name": "Compass RE Texas, LLC",
      "phone": "+1 555-0100",
      "listing_address": "1414 Karen Ave #2",
      "listing_price": "$1,300,000",
      "listing_url": "https://www.trulia.com/home/1414-karen-ave-2-austin-tx-78757-467092745"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Trulia Real Estate Agents",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trulia/agents" \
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
