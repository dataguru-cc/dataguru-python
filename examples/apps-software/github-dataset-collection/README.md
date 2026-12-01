# GitHub AI Dataset & Documentation Collection API: Python example

Extract structured documentation sections, code snippets, file trees, and issue QA instruction-tuning pairs from GitHub repositories and issues for training AI models.

A working Python example for the DataGuru **GitHub AI Dataset & Documentation Collection API**, a GitHub scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/github-dataset-collection/
- Documentation: https://dataguru.cc/documentation/github-dataset-collection/
- Endpoint: `POST https://api.dataguru.cc/api/v1/github/dataset-collection`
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
| `target` | string | yes | GitHub repository URL (e.g. psf/requests) or issue URL (e.g. psf/requests/issues/7650) |

## Response

Top-level fields: `dataset_type`, `url`, `date`, `has_readme`, `files_count`, `files`, `total_sections`, `records`, `title`, `author`, `status`, `instruction`, `input`, `output`, `all_comments`, `note`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "dataset_type": "documentation_and_code",
  "url": "https://example.com/...",
  "date": "2026-01-01T12:00:00Z",
  "has_readme": false,
  "files_count": 0,
  "files": [
    "string"
  ],
  "total_sections": 0,
  "records": [
    {
      "instruction": "string",
      "context": "string",
      "code_examples": [
        "string"
      ]
    }
  ],
  "title": "string",
  "author": "string",
  "status": "string",
  "instruction": "string",
  "input": "string",
  "output": "string",
  "all_comments": [
    {
      "text": "string",
      "code_blocks": [
        "string"
      ]
    }
  ],
  "note": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "GitHub AI Dataset & Documentation Collection",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/github/dataset-collection" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "psf/requests"}'
```

## Related APIs

- [Capterra Software Search](../../apps-software/capterra-software-search/) (https://dataguru.cc/apis/capterra-software-search/)
- [Capterra Software Details](../../apps-software/capterra-software-details/) (https://dataguru.cc/apis/capterra-software-details/)
- [TrustRadius Software Search](../../apps-software/trustradius-software-search/) (https://dataguru.cc/apis/trustradius-software-search/)
- [TrustRadius Software Details](../../apps-software/trustradius-software-details/) (https://dataguru.cc/apis/trustradius-software-details/)
- [Apple App Store App Details](../../apps-software/applestore-app/) (https://dataguru.cc/apis/applestore-app/)
- [Apple App Store Search](../../apps-software/applestore-search/) (https://dataguru.cc/apis/applestore-search/)
