# PitchBook Latest News API: Python example

Get the latest PitchBook news articles and research reports on venture capital, private equity, M&A and credit, with headlines, topics, dates, summaries and article URLs.

A working Python example for the DataGuru **PitchBook Latest News API**, a PitchBook scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pitchbook-news-latest/
- Documentation: https://dataguru.cc/documentation/pitchbook-news-latest/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/news/latest`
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
| `limit` | integer | no | Maximum number of articles to return (1-60). Default: `20`. |
| `topic` | string | no | Optional news section, e.g. "venture-capital", "private-equity", "credit" or "artificial-intelligence". Leave empty for the main news page. |

## Response

Top-level fields: `topic`, `source_url`, `results_count`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "topic": "string",
  "source_url": "https://example.com/...",
  "results_count": 0,
  "results": [
    {
      "position": 0,
      "title": "string",
      "url": "https://example.com/...",
      "content_type": "string",
      "category": "string",
      "summary": "string",
      "date": "2026-01-01T12:00:00Z",
      "read_time": "string",
      "image": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook Latest News",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/news/latest" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
