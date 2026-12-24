# PitchBook News Article Details API: Python example

Get a PitchBook news article or report page from its URL, including headline, sub-headline, authors, publish date, section, tags, lead image and full article text.

A working Python example for the DataGuru **PitchBook News Article Details API**, a PitchBook scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/pitchbook-news-details/
- Documentation: https://dataguru.cc/documentation/pitchbook-news-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/news/details`
- Price: $0.0027 per successful request ($2.70 per 1,000). New accounts get $1.00 of free credit.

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
  "url": "https://pitchbook.com/news/articles/unicorn-startups-list-trends",
  "content_type": "article",
  "title": "Unicorn companies tracker",
  "subtitle": "Our global unicorn tracker allows you to see all the billion-dollar companies formed since 2016. Explore trends in unicorn formation by filtering for geography or date.",
  "description": "Meet the latest billion-dollar startups. Explore trends in unicorn formation over time, by industry and location.",
  "authors": [
    {
      "name": "Jordan Rubio",
      "url": "https://pitchbook.com/news/author/jordan-rubio"
    }
  ],
  "published_at": "2026-12-01T18:00:00",
  "modified_at": "2026-12-01T20:52:25.091",
  "section": "Dashboards & Tools",
  "tags": [
    "Startups",
    "Unicorns",
    "Venture Capital",
    "Data Visualization",
    "VC Valuations"
  ],
  "image": "https://pitchbook.brightspotcdn.com/dims4/default/70f90ee/2147483647/strip/true/crop/1000x563+0+29/resize/1440x810!/quality/90/?url=https%3A%2F%2Fk2-prod-pitchbook-prod.s3.us-east-1.amazonaws.com%2Fbrightspot%2F08%2F75%2F1fec9cbfd324df07dbf3cf46c164%2Funi1000.jpg",
  "image_alt": "uni1000.jpg",
  "body": "PitchBook’s unicorn tracker contains all new unicorn companies formed since the beginning of 2016. Explore trends in unicorn formation by filtering the chart below by time period or geography. Click on any bar to see the list of unicorns that were created in that period.\n\nWhat is a unicorn company?\n\nThe term unicorn usually describes startups that are valued at more than $1 billion . But that…",
  "paragraphs": [
    "PitchBook’s unicorn tracker contains all new unicorn companies formed since the beginning of 2016. Explore trends in unicorn formation by filtering the chart below by time period or geography. Click on any bar to see the list of unicorns that were created in that period.",
    "What is a unicorn company?",
    "The term unicorn usually describes startups that are valued at more than $1 billion . But that definition has its pitfalls—after all, who decides what qualifies as a startup?",
    "For that reason, PitchBook defines a unicorn more narrowly as a venture-backed company that raised a round at post-money valuation of $1 billion or more. We stop considering the company a unicorn if it is no longer venture-backed because it goes public or is acquired, or if its valuation falls below the $1 billion threshold—for example, because it went out of business or had a down round.",
    "How many unicorn companies are there in the world?"
  ],
  "word_count": 580,
  "links": [
    {
      "text": "startups that are valued at more than $1 billion",
      "url": "https://pitchbook.com/blog/what-is-a-unicorn"
    },
    {
      "text": "Cowboy Ventures",
      "url": "https://pitchbook.com/profiles/investor/54892-09"
    },
    {
      "text": "Facebook",
      "url": "https://pitchbook.com/profiles/company/10695-52"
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
