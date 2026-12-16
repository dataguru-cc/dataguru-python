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
  "query": "Austin",
  "url": "https://www.redfin.com/city/30818/TX/Austin",
  "listing_type": "sale",
  "total_results": 41,
  "results": [
    {
      "property_id": "31929079",
      "url": "https://www.redfin.com/TX/Austin/12113-Black-Angus-Dr-78727/home/31929079",
      "price": "$545,000",
      "price_value": 545000.0,
      "address": {
        "street_address": "12113 Black Angus Dr",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78727",
        "full_address": "12113 Black Angus Dr, Austin, TX 78727"
      },
      "property_type": "SingleFamilyResidence",
      "bedrooms": 4,
      "bathrooms": 2.5,
      "square_footage": 2174,
      "coordinates": {
        "latitude": 30.4199931,
        "longitude": -97.7302909
      }
    },
    {
      "property_id": "31216100",
      "url": "https://www.redfin.com/TX/West-Lake-Hills/434-Brady-Ln-78746/home/31216100",
      "price": "$4,100,000",
      "price_value": 4100000.0,
      "address": {
        "street_address": "434 Brady Ln",
        "city": "West Lake Hills",
        "state": "TX",
        "zip_code": "78746",
        "full_address": "434 Brady Ln, West Lake Hills, TX 78746"
      },
      "property_type": "SingleFamilyResidence",
      "bedrooms": 5,
      "bathrooms": 6.0,
      "square_footage": 4429,
      "coordinates": {
        "latitude": 30.2777693,
        "longitude": -97.7920664
      }
    },
    {
      "property_id": "31320566",
      "url": "https://www.redfin.com/TX/Austin/10304-Nolina-Cv-78759/home/31320566",
      "price": "$1,450,000",
      "price_value": 1450000.0,
      "address": {
        "street_address": "10304 Nolina Cv",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78759",
        "full_address": "10304 Nolina Cv, Austin, TX 78759"
      },
      "property_type": "SingleFamilyResidence",
      "bedrooms": 5,
      "bathrooms": 5.0,
      "square_footage": 4750,
      "coordinates": {
        "latitude": 30.4138613,
        "longitude": -97.7788557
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
