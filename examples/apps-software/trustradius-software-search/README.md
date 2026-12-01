# TrustRadius Software Search API: Python example

Search TrustRadius by keyword and get matching business software with star scores, rating and review counts, Top Rated categories, primary category and a short description.

A working Python example for the DataGuru **TrustRadius Software Search API**, a TrustRadius scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/trustradius-software-search/
- Documentation: https://dataguru.cc/documentation/trustradius-software-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/trustradius/software/search`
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
| `limit` | integer | no | Maximum number of products to return (1-25). Default: `25`. |
| `location` | string | no | Two-letter country code to search from (default US). |
| `page` | integer | no | Results page (25 products per page). Default: `1`. |
| `query` | string | yes | Software keywords or a product name, e.g. "crm" or "project management". |
| `sort` | string | no | Sort order - relevant, reviews (most reviewed), positive (highest rated), critical (lowest rated) or alpha (name). Default: `relevant`. |

## Response

Top-level fields: `query`, `sort`, `page`, `search_url`, `total_results`, `result_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "string",
  "sort": "relevant",
  "page": 0,
  "search_url": "https://example.com/...",
  "total_results": 0,
  "result_count": 0,
  "results": [
    {
      "position": 0,
      "name": "string",
      "slug": "string",
      "url": "https://example.com/...",
      "logo": "string",
      "star_rating": 0.0,
      "ratings_count": 0,
      "review_count": 0,
      "has_score": false,
      "customer_verified": false,
      "top_rated_in": [
        "string"
      ],
      "primary_category": {
        "name": "string",
        "url": "https://example.com/..."
      },
      "alternatives_url": "https://example.com/...",
      "description": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TrustRadius Software Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/trustradius/software/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "crm"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
- [GitHub Developer Talent Sourcing & Profiles](../../apps-software/github-talent-sourcing/) (https://dataguru.cc/apis/github-talent-sourcing/)
