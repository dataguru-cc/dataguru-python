# Zillow Property Search API: Python example

Search homes for sale, for rent or recently sold on Zillow by city, neighborhood, or ZIP code.

A working Python example for the DataGuru **Zillow Property Search API**, a Zillow scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/zillow-search/
- Documentation: https://dataguru.cc/documentation/zillow-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/search`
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
| `listing_type` | string | no | Listing type: sale, rent or sold Default: `sale`. |
| `query` | string | yes | City, State or ZIP, e.g. Austin, TX |

## Response

Top-level fields: `query`, `url`, `region`, `listing_type`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "Austin",
  "url": "https://www.zillow.com/homes/Austin_rb/",
  "listing_type": "sale",
  "total_results": 41,
  "results": [
    {
      "zpid": "29503576",
      "url": "https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/",
      "price": "$375,000",
      "unformatted_price": 375000,
      "address": "7706 Cloudberry Cir, Austin, TX 78745",
      "beds": 3,
      "baths": 2,
      "area_sqft": 1090,
      "property_type": "SINGLE_FAMILY",
      "status_text": "Active",
      "img_src": "https://photos.zillowstatic.com/fp/9fc796e9cfd9a01c0d711f93bc21a056-p_e.jpg",
      "broker_name": "eXp Realty, LLC",
      "latitude": 30.185076,
      "longitude": -97.790596,
      "zestimate": 370000,
      "rent_zestimate": 2188
    },
    {
      "zpid": "29434579",
      "url": "https://www.zillow.com/homedetails/1101-Silverton-Ct-Austin-TX-78753/29434579_zpid/",
      "price": "$312,000",
      "unformatted_price": 312000,
      "address": "1101 Silverton Ct, Austin, TX 78753",
      "beds": 3,
      "baths": 3,
      "area_sqft": 1328,
      "property_type": "SINGLE_FAMILY",
      "status_text": "Active",
      "img_src": "https://photos.zillowstatic.com/fp/8c39775c61383a44fe29c4878a34efbf-p_e.jpg",
      "broker_name": "Sprout Realty",
      "latitude": 30.384905,
      "longitude": -97.66158,
      "zestimate": 308600,
      "rent_zestimate": 2121
    },
    {
      "zpid": "339448019",
      "url": "https://www.zillow.com/homedetails/8817-Whitter-Dr-84-Austin-TX-78747/339448019_zpid/",
      "price": "$325,000",
      "unformatted_price": 325000,
      "address": "8817 Whitter Dr #84, Austin, TX 78747",
      "beds": 3,
      "baths": 3,
      "area_sqft": 1844,
      "property_type": "CONDO",
      "status_text": "Active",
      "img_src": "https://photos.zillowstatic.com/fp/58b44dbc2b0d59b6ec45fdfcde48b7b3-p_e.jpg",
      "broker_name": "Christies Intl Real Estate Lone Star",
      "latitude": 30.154953,
      "longitude": -97.7573,
      "zestimate": 320200,
      "rent_zestimate": 1868
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zillow Property Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zillow/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Austin"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
