# Trulia Real Estate Search API: Python example

Search homes for sale or rent on Trulia.

A working Python example for the DataGuru **Trulia Real Estate Search API**, a Trulia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/trulia-search/
- Documentation: https://dataguru.cc/documentation/trulia-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/trulia/search`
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
| `query` | string | yes | City, State or ZIP, e.g. Austin, TX |

## Response

Top-level fields: `query`, `url`, `listing_type`, `total_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "Austin, TX",
  "url": "https://www.trulia.com/for_sale/Austin,TX/",
  "listing_type": "sale",
  "total_results": 40,
  "results": [
    {
      "zpid": "67391713",
      "url": "https://www.trulia.com/home/10221-signal-hill-rd-austin-tx-78737-67391713",
      "title": "10221 Signal Hill Rd, Austin, TX 78737",
      "address": {
        "street_address": "10221 Signal Hill Rd",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78737",
        "full_address": "10221 Signal Hill Rd, Austin, TX 78737"
      },
      "price": "$559,000",
      "price_value": 559000,
      "currency": "USD",
      "price_per_square_foot": "$417/sqft",
      "property_type": "SINGLE_FAMILY_HOME",
      "bedrooms": 3,
      "bathrooms": 2,
      "square_footage": "1,338 sqft",
      "lot_size": "1.09 acres",
      "tags": [
        "NEW - 17 HRS AGO",
        "FORECLOSURE",
        "BANK OWNED",
        "3D VIEW",
        "1.09 ACRES"
      ],
      "primary_photo": {
        "small": "https://www.trulia.com/pictures/thumbs_3/zillowstatic/fp/81e8d7bc5fc826334392061f02a05749-full.jpg",
        "medium": "https://www.trulia.com/pictures/thumbs_4/zillowstatic/fp/81e8d7bc5fc826334392061f02a05749-full.jpg",
        "__typename": "MEDIA_ImageResource",
        "large": "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/81e8d7bc5fc826334392061f02a05749-full.jpg"
      },
      "coordinates": {
        "latitude": 30.18455,
        "longitude": -97.96045
      }
    },
    {
      "zpid": "29346905",
      "url": "https://www.trulia.com/home/1704-carlotta-ln-austin-tx-78733-29346905",
      "title": "1704 Carlotta Ln, Austin, TX 78733",
      "address": {
        "street_address": "1704 Carlotta Ln",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78733",
        "full_address": "1704 Carlotta Ln, Austin, TX 78733"
      },
      "price": "$1,046,000",
      "price_value": 1046000,
      "currency": "USD",
      "price_per_square_foot": "$396/sqft",
      "property_type": "SINGLE_FAMILY_HOME",
      "bedrooms": "Studio",
      "bathrooms": 3,
      "square_footage": "2,636 sqft",
      "lot_size": "1.06 acres",
      "tags": [
        "NEW - 21 HRS AGO",
        "AUCTION",
        "1.06 ACRES"
      ],
      "primary_photo": {
        "small": "https://www.trulia.com/pictures/thumbs_3/zillowstatic/fp/a85768f42c4e068cb9b8a2e3d10e30d7-full.jpg",
        "medium": "https://www.trulia.com/pictures/thumbs_4/zillowstatic/fp/a85768f42c4e068cb9b8a2e3d10e30d7-full.jpg",
        "__typename": "MEDIA_ImageResource",
        "large": "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/a85768f42c4e068cb9b8a2e3d10e30d7-full.jpg"
      },
      "coordinates": {
        "latitude": 30.343798,
        "longitude": -97.87032
      }
    },
    {
      "zpid": "29502820",
      "url": "https://www.trulia.com/home/7504-elm-forest-rd-austin-tx-78745-29502820",
      "title": "7504 Elm Forest Rd, Austin, TX 78745",
      "address": {
        "street_address": "7504 Elm Forest Rd",
        "city": "Austin",
        "state": "TX",
        "zip_code": "78745",
        "full_address": "7504 Elm Forest Rd, Austin, TX 78745"
      },
      "price": "$497,200",
      "price_value": 497200,
      "currency": "USD",
      "price_per_square_foot": "$299/sqft",
      "property_type": "SINGLE_FAMILY_HOME",
      "bedrooms": 3,
      "bathrooms": 1,
      "square_footage": "1,658 sqft",
      "lot_size": "0.44 acres",
      "tags": [
        "NEW - 21 HRS AGO",
        "AUCTION",
        "0.44 ACRES"
      ],
      "primary_photo": {
        "small": "https://www.trulia.com/pictures/thumbs_3/zillowstatic/fp/9ac6d50f5cc77dd74bea58a3edb69b1e-full.jpg",
        "medium": "https://www.trulia.com/pictures/thumbs_4/zillowstatic/fp/9ac6d50f5cc77dd74bea58a3edb69b1e-full.jpg",
        "__typename": "MEDIA_ImageResource",
        "large": "https://www.trulia.com/pictures/thumbs_5/zillowstatic/fp/9ac6d50f5cc77dd74bea58a3edb69b1e-full.jpg"
      },
      "coordinates": {
        "latitude": 30.19203,
        "longitude": -97.80084
      }
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Trulia Real Estate Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trulia/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Austin, TX"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
