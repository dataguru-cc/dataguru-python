"""Generates examples/ and the API pages under docs/ from DataGuru's public API catalog.

Every parameter, price, endpoint and response field comes from https://api.dataguru.cc/api/v1/product-pages/,
so the examples match what the API actually serves. The example input for each API lives in
examples/params.json. Rerun this script after APIs are added or changed:

    python scripts/generate_examples.py

It needs no API key: the catalog is public.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import textwrap
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
DOCS_APIS = ROOT / "docs" / "apis"
CATALOG = "https://api.dataguru.cc/api/v1/product-pages/"
SITE = "https://dataguru.cc"
SKIP = {"inspiring-quotes",  # a free demo endpoint, not worth an example
        "disposable-email-check", "disposable-email-check-deep"}  # built-in checks, not a website: no "Scraper API" repo

# Categories that wrap a website (the rest are document parsers).
NOT_SCRAPED = {"Document Processing"}


def fetch(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": "dataguru-python-examples/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["data"]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def price_text(page: dict) -> str:
    p = page["pricing"]["customer_price"]
    unit = {"PER_RECORD": "record returned", "PER_SUCCESSFUL_REQUEST": "successful request"}.get(
        page["pricing"]["pricing_model"], "request")
    return f"${p:g} per {unit} (${p * 1000:.2f} per 1,000)"


def py_value(value) -> str:
    if isinstance(value, str):
        return json.dumps(value, ensure_ascii=False)
    return repr(value)


def call_lines(slug: str, params: dict, indent: str, target: str = "data") -> str:
    if not params:
        return f'{indent}{target} = dg.call("{slug}")'
    args = "".join(f"{indent}    {k}={py_value(v)},\n" for k, v in params.items())
    return f'{indent}{target} = dg.call(\n{indent}    "{slug}",\n{args}{indent})'


def docstring(page: dict, spec: dict) -> str:
    lines = [f"{page['title']} example.", "", textwrap.fill(page["subtitle"], 96), "",
             f"API page: {SITE}/apis/{page['slug']}/",
             f"Price:    {price_text(page)}"]
    if spec.get("chain"):
        lines.append(f"          This example also runs {spec['chain']['api']} first to find a URL, billed separately.")
    lines += ["", "Run:", "    pip install dataguru-sdk",
              '    export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc',
              "    python example.py"]
    return '"""' + "\n".join(lines) + '\n"""'


def example_py(page: dict, spec: dict, pages: dict) -> str:
    slug = page["slug"]
    head = docstring(page, spec)
    if spec.get("file"):
        return file_example(page, head)
    imports = "import json\nimport sys\n"
    helper = ""
    body = ""
    if spec.get("chain"):
        c = spec["chain"]
        imports = "import json\nimport re\nimport sys\n"
        helper = textwrap.dedent('''

            def first_url(data, pattern):
                """The first URL in an API response that matches pattern."""
                match = re.search(pattern, json.dumps(data))
                if not match:
                    sys.exit("No matching URL in the search results. Try another search.")
                return match.group(0)
            ''')
        search_name = pages[c["api"]]["name"] if c["api"] in pages else c["api"]
        body = (f"        # 1. Find a URL with {search_name}.\n"
                + call_lines(c["api"], c["params"], "        ", "search") + "\n"
                + f"        url = first_url(search, r\"{c['match']}\")\n\n"
                + f"        # 2. Get the full details for it.\n"
                + call_lines(slug, {c["param"]: "__URL__"}, "        ").replace('"__URL__"', "url"))
    else:
        note = ""
        if spec.get("placeholder"):
            note = "        # Replace the example value with a real one before running.\n"
        body = note + call_lines(slug, spec.get("params") or {}, "        ")
    return f'''{head}
{imports}
from dataguru import DataGuru, DataGuruError
{helper}

def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
{body}
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {{error}}")
'''


def file_example(page: dict, head: str) -> str:
    slug = page["slug"]
    accepted = "PDF" if slug == "pdf-parser" else "resume"
    return f'''{head}
import json
import os
import sys
import time

import httpx

from dataguru import DataGuru, DataGuruError

# Document parsing is asynchronous: uploading the file starts a job, then you poll it until it is ready.
JOB_URL = "https://api.dataguru.cc/api/v1/documents/jobs/{{job_id}}/"


def main(path):
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        job = dg.call("{slug}", file=path)  # path to a {accepted} file
    print("Job", job["job_id"], job["status"])
    headers = {{"Authorization": f"Api-Key {{os.environ['DATAGURU_API_KEY']}}"}}
    while job["status"] not in ("ready", "failed"):
        time.sleep(3)
        job = httpx.get(JOB_URL.format(job_id=job["job_id"]), headers=headers, timeout=30).json()
    if job["status"] == "failed":
        sys.exit(f"Parsing failed: {{job['error']}}")
    print(json.dumps(job["result"], indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python example.py <file>")
    try:
        main(sys.argv[1])
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {{error}}")
'''


def curl(page: dict, spec: dict) -> str:
    if spec.get("file"):
        return (f'curl -X POST "{page["endpoint_url"]}" \\\n  -H "Authorization: Api-Key $DATAGURU_API_KEY" \\\n'
                f'  -F "file=@document.pdf"')
    params = spec.get("params") or ({spec["chain"]["param"]: "URL_FROM_SEARCH"} if spec.get("chain") else {})
    if page["http_method"] == "GET":
        url = page["endpoint_url"] + ("?" + urlencode(params) if params else "")
        return f'curl "{url}" \\\n  -H "Authorization: Api-Key $DATAGURU_API_KEY"'
    body = json.dumps(params, ensure_ascii=False).replace("'", "'\\''")
    return (f'curl -X POST "{page["endpoint_url"]}" \\\n  -H "Authorization: Api-Key $DATAGURU_API_KEY" \\\n'
            f'  -H "Content-Type: application/json" \\\n  -d \'{body}\'')


def params_table(page: dict) -> str:
    if not page["parameters"]:
        return "This API takes no parameters."
    rows = ["| Parameter | Type | Required | Description |", "| --- | --- | --- | --- |"]
    for p in page["parameters"]:
        desc = re.sub(r"\s+", " ", p["description"] or "").replace("|", "\\|")
        if p.get("default_value") not in (None, "") and "default" not in desc.lower():
            desc += f" Default: `{p['default_value']}`."
        rows.append(f"| `{p['name']}` | {p['data_type']} | {'yes' if p['required'] else 'no'} | {desc} |")
    return "\n".join(rows)


def readme(page: dict, spec: dict, folder_of: dict, pages: dict) -> str:
    slug = page["slug"]
    brand = spec.get("brand")
    scraped = page["category"] not in NOT_SCRAPED
    intro = page["subtitle"]
    kind = (f"A working Python example for the DataGuru **{page['title']}**, a {brand} scraper API that returns "
            f"clean JSON. DataGuru runs the scraping, proxies and retries; you send one request."
            if scraped and brand else f"A working Python example for the DataGuru **{page['title']}**.")
    related = [r for r in page.get("related") or [] if r.get("slug") in folder_of]
    rel = ""
    if related:
        rel = "\n## Related APIs\n\n" + "\n".join(
            f"- [{r['name']}](../../{folder_of[r['slug']]}/) ({SITE}/apis/{r['slug']}/)" for r in related) + "\n"
    chain_note = ""
    if spec.get("chain"):
        c = spec["chain"]
        chain_note = (f"\nThe example first calls [{pages[c['api']]['name']}](../../{folder_of[c['api']]}/) to find a "
                      f"`{c['param']}`, then passes it to this API. Both calls are billed.\n")
    run = ("python example.py document.pdf" if spec.get("file") else "python example.py")
    return f"""# {page['title']}: Python example

{intro}

{kind}

- API page: {SITE}/apis/{slug}/
- Documentation: {SITE}/documentation/{page.get('docs_slug') or slug}/
- Endpoint: `{page['http_method']} {page['endpoint_url']}`
- Price: {price_text(page)}. New accounts get ${page['free_balance']:.2f} of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
{run}
```
{chain_note}
See [`example.py`](example.py).

## Parameters

{params_table(page)}

## Response

{"Top-level fields: " + ", ".join(f"`{f}`" for f in page['response_fields']) + ", plus `_metadata`." if page['response_fields'] else ""}
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{page['sample_response']}
```

## cURL

```bash
{curl(page, spec)}
```
{rel}"""


def docs_page(category: str, items: list, folder_of: dict, specs: dict) -> str:
    out = [f"# {category} APIs", "",
           f"Python examples for DataGuru's {category.lower()} APIs. Each one links to a runnable script in the "
           f"[GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the "
           f"API's page on dataguru.cc.", ""]
    for page in items:
        spec = specs[page["slug"]]
        out += [f"## {page['title']}", "", page["subtitle"], "",
                f"- API page: [{SITE}/apis/{page['slug']}/]({SITE}/apis/{page['slug']}/)",
                f"- Endpoint: `{page['http_method']} {page['endpoint_url']}`",
                f"- Price: {price_text(page)}",
                f"- Example: [examples/{folder_of[page['slug']]}](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/{folder_of[page['slug']]})",
                "", "```python", example_py(page, spec, {}).split('"""', 2)[2].strip() if not spec.get("chain") else
                "# See the linked example: it runs a search first to find a URL.", "```", "",
                params_table(page), ""]
    return "\n".join(out)


def main():
    specs = json.loads((EXAMPLES / "params.json").read_text())
    summaries = [s for s in fetch(CATALOG) if s["slug"] not in SKIP]
    with ThreadPoolExecutor(6) as ex:
        pages = {p["slug"]: p for p in ex.map(lambda s: fetch(CATALOG + s["slug"] + "/"), summaries)}
    missing = sorted(set(pages) - set(specs))
    if missing:
        sys.exit(f"Add example inputs to examples/params.json for: {', '.join(missing)}")

    folder_of = {s: f"{slugify(p['category'])}/{s}" for s, p in pages.items()}
    for d in EXAMPLES.iterdir():
        if d.is_dir():
            shutil.rmtree(d)
    if DOCS_APIS.exists():
        shutil.rmtree(DOCS_APIS)
    DOCS_APIS.mkdir(parents=True)

    by_cat: dict = {}
    for slug, page in sorted(pages.items(), key=lambda kv: (kv[1]["category"], kv[1]["name"])):
        folder = EXAMPLES / folder_of[slug]
        folder.mkdir(parents=True)
        (folder / "example.py").write_text(example_py(page, specs[slug], pages))
        (folder / "README.md").write_text(readme(page, specs[slug], folder_of, pages))
        by_cat.setdefault(page["category"], []).append(page)

    index = ["# DataGuru API examples", "",
             f"Runnable Python examples for all {len(pages)} DataGuru APIs, generated from the live catalog by "
             "[`scripts/generate_examples.py`](../scripts/generate_examples.py). Each folder has an `example.py` and a "
             "README with the parameters, response shape, price and a cURL equivalent.", "",
             "```bash", "pip install dataguru-sdk", 'export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc',
             "python examples/e-commerce/1688-product-search/example.py", "```", ""]
    for cat, items in by_cat.items():
        index += [f"## {cat}", "", "| API | Price | Example |", "| --- | --- | --- |"]
        index += [f"| [{p['name']}]({SITE}/apis/{p['slug']}/) | ${p['pricing']['customer_price']:g} | "
                  f"[{folder_of[p['slug']]}]({folder_of[p['slug']]}/) |" for p in items]
        index.append("")
        (DOCS_APIS / f"{slugify(cat)}.md").write_text(docs_page(cat, items, folder_of, specs))
    (EXAMPLES / "README.md").write_text("\n".join(index))
    nav = "\n".join(f"      - {cat}: apis/{slugify(cat)}.md" for cat in by_cat)
    (ROOT / "docs" / "nav_apis.yml").write_text(nav + "\n")
    print(f"Wrote {len(pages)} examples in {len(by_cat)} categories.")


if __name__ == "__main__":
    main()
