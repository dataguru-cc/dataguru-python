# Zillow Property Details API: Python example

Scrape comprehensive Zillow home details, Zestimate, price history, property taxes, and school data.

A working Python example for the DataGuru **Zillow Property Details API**, a Zillow scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/zillow-property-details/
- Documentation: https://dataguru.cc/documentation/zillow-property-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/zillow/property-details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Zillow Property Search](../../real-estate/zillow-search/) to find a `target_input`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target_input` | string | yes | Zillow property URL or ZPID |

## Response

Top-level fields: `url`, `title`, `description`, `primary_photo`, `zpid`, `price`, `zestimate`, `rent_zestimate`, `bedrooms`, `bathrooms`, `living_area_sqft`, `year_built`, `home_type`, `home_status`, `days_on_zillow`, `address`, `latitude`, `longitude`, `photos`, `price_history`, `tax_history`, `schools_and_neighborhood`, `schools`, `neighborhood`, `shopping_centers`, `hoa_fee`, `lot_size`, `heating`, `cooling`, `parking`, `agent`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://www.zillow.com/homedetails/8817-Whitter-Dr-84-Austin-TX-78747/339448019_zpid/",
  "title": "8817 Whitter Dr #84, Austin, TX 78747 | MLS #2117803 | Zillow",
  "description": "Zillow has 36 photos of this $325,000 3 beds, 3 baths, 1,844 Square Feet condo home located at 8817 Whitter Dr #84, Austin, TX 78747 built in 2020. MLS #2117803.",
  "primary_photo": "https://photos.zillowstatic.com/fp/58b44dbc2b0d59b6ec45fdfcde48b7b3-cc_ft_1536.jpg",
  "zpid": "339448019",
  "price": 325000,
  "zestimate": 320200,
  "rent_zestimate": 1868,
  "bedrooms": 3,
  "bathrooms": 3,
  "living_area_sqft": 1844,
  "year_built": 2020,
  "home_type": "CONDO",
  "home_status": "FOR_SALE",
  "days_on_zillow": 6,
  "address": {
    "street": "8817 Whitter Dr #84",
    "city": "Austin",
    "state": "TX",
    "zipcode": "78747"
  },
  "latitude": 30.154953,
  "longitude": -97.7573,
  "photos": [
    "https://photos.zillowstatic.com/fp/58b44dbc2b0d59b6ec45fdfcde48b7b3-cc_ft_1536.jpg",
    "https://photos.zillowstatic.com/fp/9808bd984c8b802985f518d40d6ab3c4-cc_ft_1536.jpg",
    "https://photos.zillowstatic.com/fp/8f8ac7b14ccde7cb280fce6831229d76-cc_ft_1536.jpg",
    "https://photos.zillowstatic.com/fp/45d2631939b2050b1c27ade81ef9f29f-cc_ft_1536.jpg",
    "https://photos.zillowstatic.com/fp/84561cf5b977aebe61692074e9ebc3bb-cc_ft_1536.jpg"
  ],
  "price_history": [
    {
      "date": "2026-12-09",
      "time": 1796774400000,
      "price": 325000,
      "pricePerSquareFoot": 176,
      "priceChangeRate": 0,
      "event": "Listed for sale",
      "source": "Unlock MLS",
      "buyerAgent": null,
      "sellerAgent": null,
      "showCountyLink": false,
      "postingIsRental": false,
      "attributeSource": {
        "infoString1": "2117803",
        "infoString2": "Unlock MLS",
        "infoString3": "https://photos.zillowstatic.com/fp/410aa80cbd8a38ab49e64bd71d94162b-zillow_web_logo_inf_11.jpg"
      }
    }
  ],
  "tax_history": [
    {
      "time": 1765804896761,
      "taxPaid": 9277.02,
      "taxIncreaseRate": -0.129247,
      "value": 395362,
      "valueIncreaseRate": -0.15323724
    },
    {
      "time": 1734268896761,
      "taxPaid": 10654.02,
      "taxIncreaseRate": -0.03331234,
      "value": 466910,
      "valueIncreaseRate": -0.106419705
    },
    {
      "time": 1702646496761,
      "taxPaid": 11021.16,
      "taxIncreaseRate": -0.013393883,
      "value": 522516,
      "valueIncreaseRate": 0.01732614
    }
  ],
  "schools_and_neighborhood": {
    "neighborhood": "Bluff Springs",
    "assigned_schools": [
      {
        "level": "Primary",
        "name": "Blazier Elementary School",
        "grades": "PK-6",
        "distance_miles": 0.4,
        "greatschools_rating": 6
      },
      {
        "level": "Middle",
        "name": "Paredes Middle School",
        "grades": "6-8",
        "distance_miles": 3.3,
        "greatschools_rating": 2
      }
    ],
    "shopping_centers": [],
    "walk_score": null,
    "transit_score": null,
    "bike_score": null,
    "flood_hazard_score": null
  },
  "schools": [
    {
      "level": "Primary",
      "name": "Blazier Elementary School",
      "grades": "PK-6",
      "distance_miles": 0.4,
      "greatschools_rating": 6
    },
    {
      "level": "Middle",
      "name": "Paredes Middle School",
      "grades": "6-8",
      "distance_miles": 3.3,
      "greatschools_rating": 2
    },
    {
      "level": "High",
      "name": "Akins High School",
      "grades": "9-12",
      "distance_miles": 2.6,
      "greatschools_rating": 4
    }
  ],
  "neighborhood": "Bluff Springs",
  "shopping_centers": [],
  "hoa_fee": "$60 monthly",
  "lot_size": "4,255 sqft",
  "heating": [
    "Central"
  ],
  "cooling": [
    "Ceiling Fan(s)",
    "Central Air"
  ],
  "parking": [
    "Detached",
    "Driveway",
    "Garage",
    "Garage Door Opener"
  ],
  "agent": {
    "name": "Brooke Roeder",
    "phone": "+1 555-0100",
    "email": null,
    "broker_name": "Christies Intl Real Estate Lone Star",
    "broker_phone": "+1 555-0100",
    "mls_id": "2117803",
    "mls_name": "Unlock MLS"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Zillow Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zillow/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target_input": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Redfin Apartments Search](../../real-estate/redfin-apartments/) (https://dataguru.cc/apis/redfin-apartments/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
