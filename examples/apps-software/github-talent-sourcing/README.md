# GitHub Developer Talent Sourcing & Profiles API: Python example

Scrape GitHub developer profile information for technical recruiting and talent sourcing, including contact links, company, location, followers, and pinned repositories with stars.

A working Python example for the DataGuru **GitHub Developer Talent Sourcing & Profiles API**, a GitHub scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/github-talent-sourcing/
- Documentation: https://dataguru.cc/documentation/github-talent-sourcing/
- Endpoint: `POST https://api.dataguru.cc/api/v1/github/talent-sourcing`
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
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | GitHub username (e.g. torvalds, tiangolo) or full GitHub profile URL |

## Response

Top-level fields: `profile_url`, `username`, `full_name`, `bio`, `company`, `location`, `website`, `public_email`, `social_links`, `followers`, `following`, `pinned_repositories`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "profile_url": "https://github.com/sindresorhus",
  "username": "sindresorhus",
  "full_name": "Sindre Sorhus",
  "bio": "Full-Time Open-Sourcerer. Focused on Swift & JavaScript. Makes macOS apps, CLI tools, npm packages.",
  "company": "",
  "location": "",
  "website": "https://sindresorhus.com/apps",
  "public_email": "",
  "social_links": [
    "https://twitter.com/sindresorhus",
    "https://mastodon.social/@sindresorhus",
    "https://bsky.app/profile/sindresorhus.com",
    "https://instagram.com/sindresorhus"
  ],
  "followers": "84.8k",
  "following": "16",
  "pinned_repositories": [
    {
      "name": "type-fest",
      "url": "https://github.com/sindresorhus/type-fest",
      "description": "A collection of essential TypeScript types",
      "language": "TypeScript",
      "stars": "17.6k",
      "forks": "744"
    },
    {
      "name": "ky",
      "url": "https://github.com/sindresorhus/ky",
      "description": "🌳 Tiny & elegant JavaScript HTTP client based on the Fetch API",
      "language": "TypeScript",
      "stars": "17.3k",
      "forks": "1.1k"
    },
    {
      "name": "KeyboardShortcuts",
      "url": "https://github.com/sindresorhus/KeyboardShortcuts",
      "description": "⌨️ Add user-customizable global keyboard shortcuts (hotkeys) to your macOS app in minutes",
      "language": "Swift",
      "stars": "2.7k",
      "forks": "253"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "GitHub Developer Talent Sourcing & Profiles",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/github/talent-sourcing" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "<github-username>"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
