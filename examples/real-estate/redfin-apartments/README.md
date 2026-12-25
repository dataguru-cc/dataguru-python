# Redfin Apartments Search API: Python example

Search apartments and rental listings on Redfin with rent ranges, amenities, and floor plans.

A working Python example for the DataGuru **Redfin Apartments Search API**, a Redfin scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/redfin-apartments/
- Documentation: https://dataguru.cc/documentation/redfin-apartments/
- Endpoint: `POST https://api.dataguru.cc/api/v1/redfin/apartments`
- Price: $0.0018 per successful request ($1.80 per 1,000). New accounts get $1.00 of free credit.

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
| `target` | string | yes | City, ZIP, or Redfin apartments URL, e.g. Austin, TX |

## Response

Top-level fields: `target`, `url`, `community_name`, `description`, `address`, `rent_range`, `contact_phone`, `total_floor_plans`, `floor_plans`, `pet_policy`, `amenities`, `primary_photo`, `photos`, `coordinates`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "target": "https://www.redfin.com/city/30818/TX/Austin/apartments-for-rent",
  "url": "https://www.redfin.com/city/30818/TX/Austin/apartments-for-rent",
  "community_name": "Apartments for Rent in Austin, TX",
  "description": "Find apartments for rent in Austin, TX, view photos, request tours, and more. Use our Austin, TX rental filters to find an apartment you'll love.",
  "address": {
    "street_address": "",
    "city": "Austin",
    "state": "TX",
    "zip_code": "",
    "full_address": "Austin, TX"
  },
  "rent_range": "$450 - $2,168/mo",
  "contact_phone": "",
  "total_floor_plans": 41,
  "floor_plans": [
    {
      "plan_name": "Mark Embers",
      "url": "https://www.redfin.com/TX/Austin/3106-Speedway-78705/home/31411205",
      "beds": 2,
      "baths": 2.0,
      "sqft": 550,
      "price": "2 bd: $1,569",
      "availability": null,
      "photo": "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/islphoto/genIsl.0_7.webp"
    },
    {
      "plan_name": "The Springs Garden Homes",
      "url": "https://www.redfin.com/TX/Austin/4716-Duval-Rd-78727/home/31927939",
      "beds": 2,
      "baths": 2.0,
      "sqft": 1020,
      "price": "$1,625+",
      "availability": null,
      "photo": "https://ssl.cdn-redfin.com/photo/rent/d2585926-9a1f-4a09-882c-4ff2ea263b6b/islphoto/genIsl.0_5.webp"
    },
    {
      "plan_name": "The Darby",
      "url": "https://www.redfin.com/TX/Manor/9910-Hill-Ln-78653/home/31478922",
      "beds": 1,
      "baths": 1.0,
      "sqft": 757,
      "price": "$1,128+",
      "availability": null,
      "photo": "https://ssl.cdn-redfin.com/photo/rent/4324de36-394a-4383-b6a1-ff500f039f07/islphoto/genIsl.0_4.webp"
    }
  ],
  "pet_policy": [],
  "amenities": [],
  "primary_photo": "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/bcsphoto/genBcs.0_7.jpg",
  "photos": [
    "https://ssl.cdn-redfin.com/vLATEST/images/logos/rocket-mortgage-logo.svg",
    "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/islphoto/genIsl.0_7.webp",
    "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/islphoto/genIsl.1_6.webp",
    "https://ssl.cdn-redfin.com/photo/rent/587702e1-3c97-482e-b822-690893b09174/islphoto/genIsl.8_4.webp",
    "https://ssl.cdn-redfin.com/photo/rent/d2585926-9a1f-4a09-882c-4ff2ea263b6b/islphoto/genIsl.0_5.webp"
  ],
  "coordinates": {
    "latitude": null,
    "longitude": null
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Redfin Apartments Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/redfin/apartments" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "Austin"}'
```

## Related APIs

- [Redfin Property Search](../../real-estate/redfin-search/) (https://dataguru.cc/apis/redfin-search/)
- [Redfin Property Details](../../real-estate/redfin-property-details/) (https://dataguru.cc/apis/redfin-property-details/)
- [Rightmove UK Property Search](../../real-estate/rightmove-search/) (https://dataguru.cc/apis/rightmove-search/)
- [Rightmove Property Details](../../real-estate/rightmove-property-details/) (https://dataguru.cc/apis/rightmove-property-details/)
- [Rightmove Estate Agents](../../real-estate/rightmove-agents/) (https://dataguru.cc/apis/rightmove-agents/)
- [Trulia Real Estate Search](../../real-estate/trulia-search/) (https://dataguru.cc/apis/trulia-search/)
