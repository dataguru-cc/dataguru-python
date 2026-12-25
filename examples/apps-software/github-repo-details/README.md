# GitHub Repository Details & Metrics API: Python example

Scrape comprehensive GitHub repository details including stars, forks, watchers, open issues, PR counts, topics, license, default branch, creation date, and description.

A working Python example for the DataGuru **GitHub Repository Details & Metrics API**, a GitHub scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/github-repo-details/
- Documentation: https://dataguru.cc/documentation/github-repo-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/github/repo-details`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `target` | string | yes | Repository in 'owner/repo' format (e.g. tiangolo/fastapi) or full GitHub repository URL |

## Response

Top-level fields: `repository_url`, `owner`, `name`, `full_name`, `description`, `website`, `stars`, `forks`, `watchers`, `open_issues`, `open_pull_requests`, `topics`, `created_date`, `license`, `default_branch`, `is_fork`, `is_archived`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "repository_url": "https://github.com/tiangolo/fastapi",
  "owner": "fastapi",
  "name": "fastapi",
  "full_name": "fastapi/fastapi",
  "description": "FastAPI framework, high performance, easy to learn, fast to code, ready for production",
  "website": "https://fastapi.tiangolo.com/",
  "stars": 105408,
  "forks": 10390,
  "watchers": 799,
  "open_issues": "1",
  "open_pull_requests": "43",
  "topics": [
    "api",
    "async",
    "fastapi",
    "framework",
    "json"
  ],
  "created_date": "2018-12-08T08:21:47.000Z",
  "license": "MIT License",
  "default_branch": "master",
  "is_fork": false,
  "is_archived": false,
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "GitHub Repository Details & Metrics",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/github/repo-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "tiangolo/fastapi"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
