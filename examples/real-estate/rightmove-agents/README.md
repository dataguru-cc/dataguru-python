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
  "query": "Manchester",
  "location_name": "Manchester, Greater Manchester",
  "url": "https://www.rightmove.co.uk/estate-agents/find.html?locationIdentifier=REGION%5E904&page=1",
  "page": 1,
  "total_pages": 28,
  "total_agents": 20,
  "agents": [
    {
      "branch_id": "51893",
      "agent_name": "222 Estates Ltd, Warrington",
      "company_name": "222 Estates Ltd",
      "branch_name": "Warrington",
      "url": "https://www.rightmove.co.uk/estate-agents/agent/222-Estates-Ltd/Warrington-51893.html",
      "address": "222 Orford Lane, Warrington, WA2 7BB",
      "services": [
        "Sales",
        "Lettings"
      ],
      "logo_url": "https://media.rightmove.co.uk/partner-logo/17826530-LOGO-1765966191.jpeg",
      "description": "Warrington is a thriving town with many landmarks and companies. There has been Mr Smiths, The Golden Gates, Warrington Wolves.......and Key Lettings. 2017 marks the end for what we once knew as Key Lettings. We thought this year is a chance for us to freshen things up a little, offer the same great service we always have- but with a few extra products.......and a new name of course!We are an…",
      "contact_url": "https://www.rightmove.co.uk/estate-agents/contactBranch.html?branchId=51893&backListLink={backQueryParam}"
    },
    {
      "branch_id": "279053",
      "agent_name": "A To Bee Property, Bury",
      "company_name": "A To Bee Property",
      "branch_name": "Bury",
      "url": "https://www.rightmove.co.uk/estate-agents/agent/A-To-Bee-Property/Bury-279053.html",
      "address": "24 Mountbatten Close, Unsworth, Bury, BL9 8PU",
      "services": [
        "Sales",
        "Lettings"
      ],
      "logo_url": "https://media.rightmove.co.uk/partner-logo/33868574-LOGO-1765968059.png",
      "description": "A To Bee Property is an independent estate agent based in Bury, run by directors Andy Burns and Kieran Anderson. We sell homes across Bury, Whitefield, Prestwich, Radcliffe and wider Greater Manchester. Andy does every valuation himself, so you deal with someone who knows your home from the first visit. We're members of The Property Ombudsman, and client money is protected through Propertymark…",
      "contact_url": "https://www.rightmove.co.uk/estate-agents/contactBranch.html?branchId=279053&backListLink={backQueryParam}"
    },
    {
      "branch_id": "103879",
      "agent_name": "A Wilson Estates, Stalybridge",
      "company_name": "A Wilson Estates",
      "branch_name": "Stalybridge",
      "url": "https://www.rightmove.co.uk/estate-agents/agent/A-Wilson-Estates/Stalybridge-103879.html",
      "address": "122 Mottram Road, Stalybridge, SK15 2QU",
      "services": [
        "Sales",
        "Lettings"
      ],
      "logo_url": "https://media.rightmove.co.uk/partner-logo/13895212-LOGO-1765971536.jpeg",
      "description": "Welcome to A Wilson EstatesA Wilson Estates is a positive and friendly Independent Estate Agency for Residential Sales, Lettings & Property Management in Stalybridge and surrounding areas.Fully committed to provide a quality service which achieves results time after time..We recognise how difficult and demanding moving home can be and as such our aim is to provide you with a service that ensures…",
      "contact_url": "https://www.rightmove.co.uk/estate-agents/contactBranch.html?branchId=103879&backListLink={backQueryParam}"
    }
  ],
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
