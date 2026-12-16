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
  "query": "London",
  "url": "https://www.zoopla.co.uk/for-sale/property/london/?pn=1",
  "listing_type": "sale",
  "page": 1,
  "total_results": 50000,
  "results": [
    {
      "property_id": "74642685",
      "url": "https://www.zoopla.co.uk/for-sale/details/74642685/",
      "price": {
        "amount": 269950,
        "currency": "GBP",
        "display_price": "£269,950",
        "price_qualifier": null
      },
      "bedrooms": 2,
      "bathrooms": 1,
      "receptions": 1,
      "property_type": null,
      "address": "Memorial Close, Heston TW5",
      "summary": "Offered to the market with no onward chain and benefiting from an exceptionally long lease of approximately 940 years, this ...",
      "main_image": "https://lid.zoocdn.com/645/430/3f3ce5ebe066124f43053b73a8c41c79afe45889.jpg:p",
      "agent": {
        "branch_name": "DBK Estate Agents - Heston",
        "logo_url": "https://st.zoocdn.com/zoopla_static_agent_logo_(628196).png"
      },
      "added_or_reduced": "Listed on 30th Oct 2026"
    },
    {
      "property_id": "71705677",
      "url": "https://www.zoopla.co.uk/for-sale/details/71705677/",
      "price": {
        "amount": 290000,
        "currency": "GBP",
        "display_price": "£290,000",
        "price_qualifier": null
      },
      "bedrooms": 2,
      "bathrooms": 1,
      "receptions": 1,
      "property_type": null,
      "address": "Ashburton Road, Croydon CR0",
      "summary": "Lovely two bedroom ground floor maisonette in this purpose built block just a short walk from Addiscombe High Street and tram ...",
      "main_image": "https://lid.zoocdn.com/645/430/d0c9e5426d725dfa1097ea36a7f44a67417d9469.jpg:p",
      "agent": {
        "branch_name": "Streets Ahead - Croydon",
        "logo_url": "https://st.zoocdn.com/zoopla_static_agent_logo_(773845).png"
      },
      "added_or_reduced": "Listed on 3rd Nov 2025"
    },
    {
      "property_id": "73361426",
      "url": "https://www.zoopla.co.uk/for-sale/details/73361426/",
      "price": {
        "amount": 455000,
        "currency": "GBP",
        "display_price": "£455,000",
        "price_qualifier": null
      },
      "bedrooms": 1,
      "bathrooms": 1,
      "receptions": 1,
      "property_type": null,
      "address": "Rendel House, 20 Goodluck Hope, London E14",
      "summary": "Positioned on the third floor of the sought after Goodluck Hope development, this immaculate west facing apartment offers a ...",
      "main_image": "https://lid.zoocdn.com/645/430/e97d5660e2e0dfdf38ff6b1fdeb1833ba1e32371.jpg:p",
      "agent": {
        "branch_name": "JOHNS&CO - Canning Town",
        "logo_url": "https://st.zoocdn.com/zoopla_static_agent_logo_(505166).png"
      },
      "added_or_reduced": "Listed on 3rd Jun 2026"
    }
  ],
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
