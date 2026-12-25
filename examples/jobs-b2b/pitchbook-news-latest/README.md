# PitchBook Latest News API: Python example

Get the latest PitchBook news articles and research reports on venture capital, private equity, M&A and credit, with headlines, topics, dates, summaries and article URLs.

A working Python example for the DataGuru **PitchBook Latest News API**, a PitchBook scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pitchbook-news-latest/
- Documentation: https://dataguru.cc/documentation/pitchbook-news-latest/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/news/latest`
- Price: $0.0031 per successful request ($3.10 per 1,000). New accounts get $1.00 of free credit.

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
  "topic": null,
  "source_url": "https://pitchbook.com/news",
  "results_count": 20,
  "results": [
    {
      "position": 5,
      "title": "94% of AI assistant funding is in startups Big Tech could copy today",
      "url": "https://pitchbook.com/news/articles/94-of-ai-assistant-funding-is-in-startups-big-tech-could-copy-today",
      "content_type": "article",
      "category": "AI & ML",
      "summary": null,
      "date": "Today",
      "read_time": "2 min read",
      "image": null
    },
    {
      "position": 11,
      "title": "Artificial Intelligence Outlook: Generational Opportunities Emerge—Our Top 12 Investment Ideas",
      "url": "https://pitchbook.com/news/reports/2027-artificial-intelligence-outlook-generational-opportunities-emerge-our-top-12-investment-ideas",
      "content_type": "report",
      "category": "AI Outlook",
      "summary": "Our 2027 Artificial Intelligence Outlook identifies the top AI subsectors to watch within our emerging technology verticals in the upcoming year.",
      "date": "November 23rd, 2026",
      "read_time": null,
      "image": "https://pitchbook.brightspotcdn.com/dims4/default/5734517/2147483647/strip/true/crop/1650x2200+50+0/resize/375x500!/quality/90/?url=https%3A%2F%2Fk2-prod-pitchbook-prod.s3.us-east-1.amazonaws.com%2Fbrightspot%2F8e%2Ff6%2F531ad7c548a19c32015de540bc7c%2F2027-outlooks-ai-socials-1700x2200-vertical-cover.png"
    },
    {
      "position": 12,
      "title": "Sector-by-Sector PE Outlook",
      "url": "https://pitchbook.com/news/reports/2027-sector-by-sector-pe-outlook",
      "content_type": "report",
      "category": "Industry PE Outlook",
      "summary": "Our 2027 Sector-by-Sector PE Outlook forecasts trends that will shape PE-backed industries in the upcoming year.",
      "date": "November 23rd, 2026",
      "read_time": null,
      "image": "https://pitchbook.brightspotcdn.com/dims4/default/0537d18/2147483647/strip/true/crop/1650x2200+0+0/resize/375x500!/quality/90/?url=https%3A%2F%2Fk2-prod-pitchbook-prod.s3.us-east-1.amazonaws.com%2Fbrightspot%2Fbb%2Fb8%2Ff76c43044237a6f8c3883d094cc5%2F2027-outlooks-industry-pe-socials-1700x2200-vertical-cover.png"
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
