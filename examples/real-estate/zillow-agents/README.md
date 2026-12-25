# Zillow Real Estate Agents API: Python example

Search top real estate agents and brokers on Zillow with ratings and recent sales.

A working Python example for the DataGuru **Zillow Real Estate Agents API**, a Zillow scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/zillow-agents/
- Documentation: https://dataguru.cc/documentation/zillow-agents/
- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/agents`
- Price: $0.0017 per successful request ($1.70 per 1,000). New accounts get $1.00 of free credit.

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
  "type": "directory",
  "location": "Austin, TX",
  "url": "https://www.zillow.com/professionals/real-estate-agent-reviews/austin-tx/",
  "total_agents": 15,
  "agents": [
    {
      "name": "Status: TEAM 5.0 stars (3,146) Realty Austin Compass Realty Austin Compass $17K - $5M team price range 284 team sales last 12 months 11,685 team sales in Austin",
      "profile_url": "https://www.zillow.com/profile/Realty%20Austin",
      "phone": "",
      "email": ""
    },
    {
      "name": "Status: TEAM 5.0 stars (2,247) Eric Bramlett Bramlett Partners $99K - $9M team price range 722 team sales last 12 months 3,372 team sales in Austin",
      "profile_url": "https://www.zillow.com/profile/ericbramlett",
      "phone": "",
      "email": ""
    },
    {
      "name": "Status: TEAM 5.0 stars (831) Lindsay Neuren Compass RE $150K - $12M team price range 346 team sales last 12 months 1,454 team sales in Austin",
      "profile_url": "https://www.zillow.com/profile/speedandneurengroup",
      "phone": "",
      "email": ""
    }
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
