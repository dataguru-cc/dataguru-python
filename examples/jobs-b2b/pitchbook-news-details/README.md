# PitchBook News Article Details API: Python example

Get a PitchBook news article or report page from its URL, including headline, sub-headline, authors, publish date, section, tags, lead image and full article text.

A working Python example for the DataGuru **PitchBook News Article Details API**, a PitchBook scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pitchbook-news-details/
- Documentation: https://dataguru.cc/documentation/pitchbook-news-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/news/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `article_url` | string | yes | Full PitchBook news article URL (e.g. https://pitchbook.com/news/articles/unicorn-startups-list-trends). |

## Response

Top-level fields: `url`, `content_type`, `title`, `subtitle`, `description`, `authors`, `published_at`, `modified_at`, `section`, `tags`, `image`, `image_alt`, `body`, `paragraphs`, `word_count`, `links`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "url": "https://example.com/...",
  "content_type": "string",
  "title": "string",
  "subtitle": "string",
  "description": "string",
  "authors": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "published_at": "2026-01-01T12:00:00Z",
  "modified_at": "2026-01-01T12:00:00Z",
  "section": "string",
  "tags": [
    "string"
  ],
  "image": "string",
  "image_alt": "string",
  "body": "string",
  "paragraphs": [
    "string"
  ],
  "word_count": 0,
  "links": [
    {
      "text": "string",
      "url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook News Article Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/news/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"article_url": "https://pitchbook.com/news/articles/unicorn-startups-list-trends"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
