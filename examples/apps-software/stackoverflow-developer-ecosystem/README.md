# Stack Overflow & GitHub Developer Ecosystem API: Python example

Scrape developer ecosystem data combining GitHub repository metrics and Stack Overflow technical Q&A with accepted answers and code blocks.

A working Python example for the DataGuru **Stack Overflow & GitHub Developer Ecosystem API**, a Stack Overflow scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/stackoverflow-developer-ecosystem/
- Documentation: https://dataguru.cc/documentation/stackoverflow-developer-ecosystem/
- Endpoint: `POST https://api.dataguru.cc/api/v1/stackoverflow/developer-ecosystem`
- Price: $0.0047 per successful request ($4.70 per 1,000). New accounts get $1.00 of free credit.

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
| `so_url` | string | no | Optional Stack Overflow question URL |
| `target` | string | yes | GitHub repository (e.g. huggingface/transformers) or Stack Overflow question URL |

## Response

Top-level fields: `repository_name`, `owner`, `repository_url`, `owner_avatar_url`, `description`, `website`, `topics`, `primary_programming_language`, `language_composition_percentages`, `star_count`, `fork_count`, `watcher_count`, `open_issue_count`, `open_pull_requests_count`, `commit_history_summary`, `default_branch`, `created_date`, `releases`, `license_type`, `is_fork`, `is_archived`, `stack_overflow`, `community_discussions`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "developer_ecosystem": {
    "repository_name": "transformers",
    "owner": "huggingface",
    "repository_url": "https://github.com/huggingface/transformers",
    "owner_avatar_url": "https://avatars.githubusercontent.com/u/25720743?v=4",
    "description": "🤗 Transformers: the model-definition framework for state-of-the-art machine learning models in text, vision, audio, and multimodal models, for both inference and training. ",
    "website": "https://huggingface.co/transformers",
    "topics": [
      "audio",
      "deep-learning",
      "deepseek",
      "gemma",
      "glm"
    ],
    "star_count": 169853,
    "fork_count": 35505,
    "watcher_count": 1263,
    "open_issue_count": 353,
    "open_pull_requests_count": 873,
    "default_branch": "main",
    "created_date": "2018-10-29T13:56:00.000Z",
    "license_type": "Apache-2.0",
    "is_fork": false,
    "is_archived": false,
    "primary_programming_language": "Python",
    "language_composition_percentages": {
      "Python": 99.9,
      "Dockerfile": 0.1,
      "Makefile": 0.0,
      "Shell": 0.0,
      "HCL": 0.0
    },
    "releases": [
      "v5.27.1",
      "v5.27.0",
      "v5.26.0",
      "v5.25.1",
      "v5.25.0"
    ],
    "stack_overflow": null,
    "community_discussions": []
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Stack Overflow & GitHub Developer Ecosystem",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/stackoverflow/developer-ecosystem" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "huggingface/transformers"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
