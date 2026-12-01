# Stack Overflow & GitHub Developer Ecosystem API: Python example

Scrape developer ecosystem data combining GitHub repository metrics and Stack Overflow technical Q&A with accepted answers and code blocks.

A working Python example for the DataGuru **Stack Overflow & GitHub Developer Ecosystem API**, a Stack Overflow scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/stackoverflow-developer-ecosystem/
- Documentation: https://dataguru.cc/documentation/stackoverflow-developer-ecosystem/
- Endpoint: `POST https://api.dataguru.cc/api/v1/stackoverflow/developer-ecosystem`
- Price: $0.0055 per successful request ($5.50 per 1,000). New accounts get $1.00 of free credit.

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
    "repository_name": "string",
    "owner": "string",
    "repository_url": "https://example.com/...",
    "owner_avatar_url": "https://example.com/...",
    "description": "string",
    "website": "string",
    "topics": [
      "string"
    ],
    "primary_programming_language": "string",
    "language_composition_percentages": {},
    "star_count": 0,
    "fork_count": 0,
    "watcher_count": 0,
    "open_issue_count": 0,
    "open_pull_requests_count": 0,
    "commit_history_summary": "string",
    "default_branch": "string",
    "created_date": "2026-01-01T12:00:00Z",
    "releases": [
      "string"
    ],
    "license_type": "string",
    "is_fork": false,
    "is_archived": false,
    "stack_overflow": {
      "question_id": "1234567890",
      "question_url": "https://example.com/...",
      "question_title": "string",
      "question_tags": [
        "string"
      ],
      "question_score": 0,
      "view_count": "string",
      "asked_by": {
        "name": "string",
        "profile_url": "https://example.com/...",
        "reputation": "string"
      },
      "asked_date": "2026-01-01T12:00:00Z",
      "last_activity_date": "2026-01-01T12:00:00Z",
      "question_body": "string",
      "accepted_answer": false,
      "code_blocks": [
        "string"
      ],
      "date": "2026-01-01T12:00:00Z",
      "answers_count": 0,
      "answers": [
        {
          "answer_id": "1234567890",
          "score": 0,
          "is_accepted": false,
          "author": {},
          "date": "2026-01-01T12:00:00Z",
          "body": "string",
          "code_blocks": [
            "string"
          ]
        }
      ],
      "related_questions": [
        {
          "title": "string",
          "url": "https://example.com/...",
          "votes": 0
        }
      ]
    },
    "community_discussions": [
      {
        "title": "string",
        "url": "https://example.com/...",
        "votes": 0,
        "answers_count": 0,
        "tags": [
          "string"
        ]
      }
    ]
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
