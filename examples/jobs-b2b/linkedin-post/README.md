# LinkedIn Post API: Python example

Scrape a public LinkedIn post or Pulse article for text, author, timestamp and reaction counts when available.

A working Python example for the DataGuru **LinkedIn Post API**, a LinkedIn scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/linkedin-post/
- Documentation: https://dataguru.cc/documentation/linkedin-post/
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/post`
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
| `post_url` | string | yes | LinkedIn post, feed update, or pulse article URL. |

## Response

Top-level fields: `feed_and_articles`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "feed_and_articles": {
    "headline": "Leadership Tomorrow Develops Sector-Savvy Leaders for Regional Challenges",
    "post_text": "Housing affordability, climate resilience, public safety: our region's toughest challenges need leaders who can work across sectors. Since 1982, Leadership Tomorrow has developed those leaders, with a network of more than 4,000 people. We close the series with one of our own.\n\nMicrosoft's Nykeesha spent four and a half months working full time on our 2017 Giving Campaign and now serves on the…",
    "author_profile": "microsoft",
    "author_profile_url": "https://www.linkedin.com/in/jorailaurenceo",
    "timestamp": "",
    "reaction_breakdown": {
      "likes": 187,
      "loves": "",
      "insightful": "",
      "curious": ""
    },
    "comment_count": 30,
    "share_count": "",
    "comment_thread": [
      {
        "author": "Jorai Laurenceo",
        "text": "The leaders a city really needs usually learn the job somewhere other than their day job.\n⠀\nMicrosoft letting someone spend months on a giving campaign full time is how that starts.",
        "replies": []
      },
      {
        "author": "Abdul Ali T P",
        "text": "As a founder who works with startup communities, I believe strong ecosystems are built by people who give their time before they get anything back. Programs like Leadership Tomorrow turn that mindset into lasting impact. Inspiring example of cross-sector leadership.",
        "replies": []
      }
    ],
    "poll": "",
    "url": "https://www.linkedin.com/posts/microsoft_housing-affordability-climate-resilience-activity-7533220808010174464--_aR"
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "LinkedIn Post",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/linkedin/post" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_url": "https://www.linkedin.com/posts/<post-slug>"}'
```

## Related APIs

- [Monster Job Search](../../jobs-b2b/monster-job-search/) (https://dataguru.cc/apis/monster-job-search/)
- [Monster Job Details](../../jobs-b2b/monster-job-details/) (https://dataguru.cc/apis/monster-job-details/)
- [Glassdoor Company Reviews](../../jobs-b2b/glassdoor-company-reviews/) (https://dataguru.cc/apis/glassdoor-company-reviews/)
- [Glassdoor Company Salaries](../../jobs-b2b/glassdoor-company-salaries/) (https://dataguru.cc/apis/glassdoor-company-salaries/)
- [Glassdoor Company Interviews](../../jobs-b2b/glassdoor-company-interviews/) (https://dataguru.cc/apis/glassdoor-company-interviews/)
- [Crunchbase Organization Search](../../jobs-b2b/crunchbase-organization-search/) (https://dataguru.cc/apis/crunchbase-organization-search/)
