# Rightmove UK Property Search API: Python example

Search UK properties for sale or to rent on Rightmove.

A working Python example for the DataGuru **Rightmove UK Property Search API**, a Rightmove scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/rightmove-search/
- Documentation: https://dataguru.cc/documentation/rightmove-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/search`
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
| `channel` | string | no | Channel: buy or rent Default: `buy`. |
| `location` | string | yes | UK town, postcode, or region, e.g. Manchester, London |
| `page` | integer | no | Results page number Default: `1`. |

## Response

Top-level fields: `query`, `url`, `listing_type`, `total_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "Manchester",
  "url": "https://www.rightmove.co.uk/property-for-sale/find.html?locationIdentifier=REGION%5E904&index=0",
  "listing_type": "sale",
  "total_results": 6484,
  "results": [
    {
      "property_id": "96241650",
      "url": "https://www.rightmove.co.uk/properties/96241650#/?channel=RES_BUY",
      "price": {
        "amount": 249950,
        "currency": "GBP",
        "display_price": "£249,950",
        "price_qualifier": "Offers in Region of"
      },
      "bedrooms": 1,
      "bathrooms": 1,
      "property_type": "1 bedroom apartment for sale",
      "address": "West One, Manchester M50",
      "summary": "1-bedroom apartment close to Salford Quays with high projected NET yields.",
      "main_image": "https://media.rightmove.co.uk:443/dir/crop/10:9-16:9/property-photo/db7c0ca2e/96241650/db7c0ca2e2ce90bf0e70f928e79682e1_max_476x317.jpeg",
      "agent": {
        "branch_name": "RW Invest, Manchester",
        "display_address": "/estate-agents/agent/RW-Invest/Manchester-79755.html"
      },
      "added_or_reduced": "new on 2026-12-08T10:57:13Z"
    },
    {
      "property_id": "94405431",
      "url": "https://www.rightmove.co.uk/properties/94405431#/?channel=RES_BUY",
      "price": {
        "amount": 3500000,
        "currency": "GBP",
        "display_price": "£3,500,000",
        "price_qualifier": "Guide Price"
      },
      "bedrooms": 3,
      "bathrooms": 2,
      "property_type": "3 bedroom penthouse for sale",
      "address": "Great Bridgewater Street, Manchester",
      "summary": "***A rare opportunity to acquire one of Manchester's most significant luxury homes.\n***",
      "main_image": "https://media.rightmove.co.uk:443/dir/crop/10:9-16:9/property-photo/f0df498af/94405431/f0df498af54aa93ae9fc46fd0c87a10e_max_476x317.png",
      "agent": {
        "branch_name": "TK Property Group Ltd, Covering Manchester",
        "display_address": "/estate-agents/agent/TK-Property-Group-Ltd/Covering-Manchester-269975.html"
      },
      "added_or_reduced": "new on 2026-10-16T15:50:09Z"
    },
    {
      "property_id": "174820148",
      "url": "https://www.rightmove.co.uk/properties/174820148#/?channel=RES_BUY",
      "price": {
        "amount": 3500000,
        "currency": "GBP",
        "display_price": "£3,500,000",
        "price_qualifier": "Guide Price"
      },
      "bedrooms": 3,
      "bathrooms": 4,
      "property_type": "3 bedroom penthouse for sale",
      "address": "Viadux, Albion Street, Manchester, Greater Manchester, M1",
      "summary": "Discover this exceptional penthouse at Viadux, one of Manchester’s most prestigious residential developments that merges industrial heritage with a striking contemporary design.",
      "main_image": "https://media.rightmove.co.uk:443/dir/crop/10:9-16:9/property-photo/0adb135bd/174820148/0adb135bda6e15161c8869d8255c648a_max_476x317.jpeg",
      "agent": {
        "branch_name": "Savills New Homes, New Homes North West",
        "display_address": "/estate-agents/agent/Savills-New-Homes/New-Homes-North-West-17805.html"
      },
      "added_or_reduced": "new on 2026-04-23T09:48:08Z"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Rightmove UK Property Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/rightmove/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "Manchester"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
- [Trulia Real Estate Search](../../real-estate/trulia-search/) (https://dataguru.cc/apis/trulia-search/)
