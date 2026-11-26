# Document Processing APIs

Python examples for DataGuru's document processing APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Bulk Resume Parser API

Upload a resume and get back structured candidate data (contact info, skills, experience, education). Async: submit a job, then poll for the result.

- API page: [https://dataguru.cc/apis/resume-parser/](https://dataguru.cc/apis/resume-parser/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/documents/resume-parser/jobs`
- Price: $0.03 per request ($30.00 per 1,000)
- Example: [examples/document-processing/resume-parser](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/document-processing/resume-parser)

```python
import json
import os
import sys
import time

import httpx

from dataguru import DataGuru, DataGuruError

# Document parsing is asynchronous: uploading the file starts a job, then you poll it until it is ready.
JOB_URL = "https://api.dataguru.cc/api/v1/documents/jobs/{job_id}/"


def main(path):
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        job = dg.call("resume-parser", file=path)  # path to a resume file
    print("Job", job["job_id"], job["status"])
    headers = {"Authorization": f"Api-Key {os.environ['DATAGURU_API_KEY']}"}
    while job["status"] not in ("ready", "failed"):
        time.sleep(3)
        job = httpx.get(JOB_URL.format(job_id=job["job_id"]), headers=headers, timeout=30).json()
    if job["status"] == "failed":
        sys.exit(f"Parsing failed: {job['error']}")
    print(json.dumps(job["result"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python example.py <file>")
    try:
        main(sys.argv[1])
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `file` | file | yes | The resume file (PDF) to parse. |
| `job_description` | string | no | Job description to score the resume against. |
| `job_title` | string | no | Job title to score the resume against. |

## PDF to JSON API

Upload a PDF and get back structured JSON/CSV. Async: submit a job, then poll for the result.

- API page: [https://dataguru.cc/apis/pdf-parser/](https://dataguru.cc/apis/pdf-parser/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/documents/pdf-parser/jobs`
- Price: $0.02 per request ($20.00 per 1,000)
- Example: [examples/document-processing/pdf-parser](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/document-processing/pdf-parser)

```python
import json
import os
import sys
import time

import httpx

from dataguru import DataGuru, DataGuruError

# Document parsing is asynchronous: uploading the file starts a job, then you poll it until it is ready.
JOB_URL = "https://api.dataguru.cc/api/v1/documents/jobs/{job_id}/"


def main(path):
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        job = dg.call("pdf-parser", file=path)  # path to a PDF file
    print("Job", job["job_id"], job["status"])
    headers = {"Authorization": f"Api-Key {os.environ['DATAGURU_API_KEY']}"}
    while job["status"] not in ("ready", "failed"):
        time.sleep(3)
        job = httpx.get(JOB_URL.format(job_id=job["job_id"]), headers=headers, timeout=30).json()
    if job["status"] == "failed":
        sys.exit(f"Parsing failed: {job['error']}")
    print(json.dumps(job["result"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python example.py <file>")
    try:
        main(sys.argv[1])
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `file` | file | yes | The PDF file to extract. |
| `key_fields` | string | no | Comma-separated list of fields to extract. |
