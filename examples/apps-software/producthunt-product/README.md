# Product Hunt Product Launch & Details API: Python example

Scrape Product Hunt product launch details, tagline, makers, upvotes, daily rank, pricing, reviews, awards, categories, and similar products.

A working Python example for the DataGuru **Product Hunt Product Launch & Details API**, a Product Hunt scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/producthunt-product/
- Documentation: https://dataguru.cc/documentation/producthunt-product/
- Endpoint: `POST https://api.dataguru.cc/api/v1/producthunt/product`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Product Hunt product slug (e.g. s-space, notion) or full product URL |

## Response

Top-level fields: `product_name`, `tagline`, `description`, `maker_user_profiles`, `launch_date`, `total_upvote_count`, `daily_rank`, `comment_discussions_count`, `external_website_link`, `rating`, `reviews_count`, `followers_count`, `pricing_type`, `pricing_details`, `logo_url`, `screenshot_urls`, `topics`, `categories`, `awards`, `social_links`, `positive_tags`, `negative_tags`, `similar_products`, `featured_reviews`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "product_launches": {
    "product_name": "Linear",
    "tagline": "The product development system for teams and agents.",
    "description": "Linear is a new species of product tool. Purpose-built for product teams with agent workflows at its core, it sets a new standard for planning and building products.\n\nLinear is the tool of choice for 20,000+ companies including OpenAI, Ramp, and Vercel.",
    "maker_user_profiles": [
      "@laander",
      "@cjc",
      "@griveau"
    ],
    "launch_date": "2019-10-30",
    "total_upvote_count": 2,
    "daily_rank": null,
    "comment_discussions_count": 1,
    "external_website_link": "https://linear.app/?ref=producthunt&utm_source=producthunt",
    "rating": 4.9,
    "reviews_count": 480,
    "followers_count": "3.3K",
    "pricing_type": "Free",
    "pricing_details": {
      "price": 0,
      "currency": "USD"
    },
    "logo_url": "https://ph-files.imgix.net/9d9aa008-ca0e-4f10-84a1-211ae6875f45.png?auto=format",
    "screenshot_urls": [
      "https://ph-files.imgix.net/35d1d856-e430-4765-8be8-69e6d2b501c5.png?auto=format&fit=crop",
      "https://ph-files.imgix.net/6e3637a5-34df-4be6-a901-e09a0ea27bfb.png?auto=format&fit=crop",
      "https://ph-files.imgix.net/9adc9dbe-b061-4ee2-807a-e08c7d980198.png?auto=format&fit=crop"
    ],
    "topics": [],
    "categories": [
      "Project management software",
      "Issue tracking software",
      "AI Agents"
    ],
    "awards": [],
    "social_links": {
      "linkedin": "https://www.linkedin.com/company/linearapp/",
      "twitter": "https://x.com/linear"
    },
    "positive_tags": [
      "task management",
      "fast performance",
      "clean interface",
      "project management",
      "intuitive design"
    ],
    "negative_tags": [
      "task management",
      "fast performance",
      "clean interface",
      "project management",
      "intuitive design"
    ],
    "similar_products": [
      {
        "name": "Jira",
        "url": "https://www.producthunt.com/products/jira"
      },
      {
        "name": "Iteration X",
        "url": "https://www.producthunt.com/products/iteration-x"
      }
    ],
    "featured_reviews": [
      {
        "author_name": "Leslie Depond",
        "author_profile": "https://www.producthunt.com/@leslie_depond",
        "rating": 4,
        "date": "2026-04-09",
        "positive_feedback": "Onboarding with Linear is near-instant, and the daily user experience is incredibly smooth. I’m a huge fan of the clean, focused interface and how seamlessly it integrates with Slack and GitHub. It’s exceptionally reliable—performance is snappy, and bugs are a rarity. While I’d love a bit more flexibility for custom workflows, I suspect that’s already on their roadmap. Highly recommended for…",
        "negative_feedback": "limited customization",
        "review_url": "https://www.producthunt.com/products/linear/reviews?review=491690"
      },
      {
        "author_name": "Emma Burrows",
        "author_profile": "https://www.producthunt.com/@emma_burrows1",
        "rating": 4,
        "date": "2025-01-27",
        "positive_feedback": "project management",
        "negative_feedback": "confusing structure",
        "review_url": "https://www.producthunt.com/products/linear/reviews?review=203515"
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Product Hunt Product Launch & Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/producthunt/product" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "notion"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
