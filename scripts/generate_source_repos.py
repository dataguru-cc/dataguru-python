"""Builds one public repo per website (<source>-scraper-api) from DataGuru's public catalog.

Each repo gets the same four example styles (DataGuru SDK, requests, asyncio + httpx, Scrapy) covering
every API for that website, plus a README with parameters, prices, response shapes and cURL.
Inputs come from dataguru-python/examples/params.json (tested values; chains for detail APIs).

    python scripts/generate_source_repos.py . <output dir>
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

CATALOG = "https://api.dataguru.cc/api/v1/product-pages/"
SITE = "https://dataguru.cc"
ORG = "https://github.com/dataguru-cc"
SDK_REPO = f"{ORG}/dataguru-python"
SDK_DOCS = "https://dataguru-python.readthedocs.io/"

# Sources folded into a bigger one, and catalog entries that are not websites.
GROUP = {"Google Images": "Google Search", "Google News": "Google Search", "Google Shopping": "Google Search",
         "TikTok Shop": "TikTok"}
EXCLUDE = {"PDF to JSON", "Resume Parser"}
REPO_NAME = {"X (Twitter)": "twitter", "Booking.com": "booking", "Investing.com": "investing-com",
             "CA State Bar": "california-state-bar",
             "NY Attorneys": "new-york-attorneys",
             "FL Attorneys": "florida-attorneys"}
LICENSE_HOLDER = "Developers 360 LLC"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "dataguru-repo-generator/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["data"]


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def price(page):
    p = page["pricing"]["customer_price"]
    unit = {"PER_RECORD": "record returned", "PER_SUCCESSFUL_REQUEST": "successful request"}.get(
        page["pricing"]["pricing_model"], "request")
    return f"${p:g} per {unit} (${p * 1000:.2f} per 1,000)"


def oneline(s):
    return re.sub(r"\s+", " ", s or "").strip()


def py(v):
    return json.dumps(v, ensure_ascii=False) if isinstance(v, str) else repr(v)


def pyliteral(obj, indent):
    """A dict/list literal formatted like hand-written Python (json.dumps is close but uses true/null)."""
    text = json.dumps(obj, indent=4, ensure_ascii=False)
    text = re.sub(r"\btrue\b", "True", re.sub(r"\bfalse\b", "False", re.sub(r"\bnull\b", "None", text)))
    return textwrap.indent(text, indent).lstrip()


def location(page, name):
    for p in page["parameters"]:
        if p["name"] == name:
            loc = (p.get("location") or "").upper()
            if loc == "QUERY" or (not loc and page["http_method"] == "GET"):
                return "query"
    return "query" if page["http_method"] == "GET" else "body"


def call_table(slugs, pages, specs):
    """The CALLS dict shared by the requests, async and Scrapy examples."""
    out = {}
    for slug in slugs:
        page, spec = pages[slug], specs[slug]
        entry = {"name": page["name"], "method": page["http_method"], "url": page["endpoint_url"],
                 "query": {}, "body": {}}
        for k, v in (spec.get("params") or {}).items():
            entry[location(page, k)][k] = v
        if spec.get("chain"):
            c = spec["chain"]
            entry["from"] = {"api": c["api"], "match": c["match"], "param": c["param"]}
            entry[location(page, c["param"])][c["param"]] = None  # filled from the search result
        if spec.get("placeholder"):
            entry["needs_input"] = True
        out[slug] = entry
    return out


def calls_block(slugs, pages, specs):
    text = pyliteral(call_table(slugs, pages, specs), "")
    # Show regexes as raw strings so they read naturally.
    return re.sub(r'"match": "((?:[^"\\]|\\.)*)"',
                  lambda m: '"match": r"' + json.loads('"' + m.group(1) + '"') + '"', text)


def header(brand, style, slugs, pages, run):
    lines = [f"{brand} scraper API: {style} example.", "",
             f"Runs DataGuru's {brand} APIs and prints the JSON they return:"]
    lines += [f"  - {pages[s]['name']}: {price(pages[s])}" for s in slugs]
    lines += ["", "Setup:", "    pip install -r requirements.txt",
              '    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc', "",
              "Run:", *[f"    {r}" for r in run]]
    return '"""' + "\n".join(lines) + '\n"""'


NEEDS_INPUT_NOTE = "# Entries marked needs_input hold a placeholder value: replace it, then run that API by name.\n"


# -- 1. DataGuru SDK, explicit code per API ---------------------------------------------------------
def sdk_example(brand, slugs, pages, specs):
    blocks = []
    funcs = []
    for slug in slugs:
        page, spec = pages[slug], specs[slug]
        fn = ("ali" if slug[0].isdigit() else "") + slug.replace("-", "_")
        if spec.get("chain"):
            c = spec["chain"]
            src = ("ali" if c["api"][0].isdigit() else "") + c["api"].replace("-", "_")
            body = (f'    """{page["name"]}. Finds a URL with {pages[c["api"]]["name"]} first (both calls are billed)."""\n'
                    f"    results = {src}(dg)\n"
                    f"    url = first_url(results, r\"{c['match']}\")\n"
                    f'    return dg.call("{slug}", {c["param"]}=url)\n')
        else:
            params = spec.get("params") or {}
            note = "    # Replace the placeholder with a real value before running.\n" if spec.get("placeholder") else ""
            args = "".join(f"        {k}={py(v)},\n" for k, v in params.items())
            call = f'dg.call(\n        "{slug}",\n{args}    )' if params else f'dg.call("{slug}")'
            body = f'    """{page["name"]}: {oneline(page["subtitle"]).replace(chr(34), chr(39))}"""\n{note}    return {call}\n'
        funcs.append(f"def {fn}(dg):\n{body}")
        blocks.append(f'    "{slug}": {fn},')
    default = [s for s in slugs if not specs[s].get("placeholder")]
    has_chain = any(specs[s].get("chain") for s in slugs)
    helper = textwrap.dedent('''

        def first_url(data, pattern):
            """The first URL in an API response that matches pattern."""
            match = re.search(pattern, json.dumps(data))
            if not match:
                raise DataGuruError("No matching URL in the search results; try another search.")
            return match.group(0)


        ''') if has_chain else "\n"
    return f'''{header(brand, "DataGuru Python SDK", slugs, pages, ["python examples/sdk_example.py            # every API below", f"python examples/sdk_example.py {default[0]}"])}
import json
{"import re" + chr(10) if has_chain else ""}import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError
{helper}{(chr(10) * 2).join(funcs)}

EXAMPLES = {{
{chr(10).join(blocks)}
}}
DEFAULT = {default!r}


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{{name}}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{{name}}: saved output/{{name}}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {{unknown}}. Choose from: {{', '.join(EXAMPLES)}}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {{error}}")
'''


# -- 2. requests --------------------------------------------------------------------------------
def requests_example(brand, slugs, pages, specs):
    return f'''{header(brand, "requests", slugs, pages, ["python examples/requests_example.py", f"python examples/requests_example.py {slugs[0]}"])}
import json
import os
import re
import sys

import requests

API_KEY = os.environ.get("DATAGURU_API_KEY") or sys.exit("Set DATAGURU_API_KEY (https://dashboard.dataguru.cc)")

# Every {brand} API: endpoint, method and example input. Parameters go in the query string or the
# JSON body as each endpoint expects. "from" means the input URL is taken from another API's results.
{NEEDS_INPUT_NOTE}CALLS = {calls_block(slugs, pages, specs)}


def run(session, name, results):
    """Calls one API (and the search it depends on, if any) and returns its JSON."""
    if name in results:
        return results[name]
    call = CALLS[name]
    query, body = dict(call["query"]), dict(call["body"])
    if "from" in call:
        src = call["from"]
        match = re.search(src["match"], json.dumps(run(session, src["api"], results)))
        if not match:
            raise RuntimeError(f"No URL found in the {{src['api']}} results")
        (query if src["param"] in query else body)[src["param"]] = match.group(0)
    response = session.request(
        call["method"], call["url"], params=query or None,
        json=body if call["method"] != "GET" else None, timeout=300,
    )
    data = response.json()
    if response.status_code >= 400 or data.get("success") is False:
        error = data.get("error") or {{}}
        raise RuntimeError(f"{{name}}: HTTP {{response.status_code}} {{error.get('code')}}: {{error.get('message')}}")
    results[name] = data
    return data


def main(names):
    with requests.Session() as session:
        session.headers["Authorization"] = f"Api-Key {{API_KEY}}"
        results = {{}}
        for name in names:
            data = run(session, name, results)
            print(f"== {{CALLS[name]['name']}} ({{name}})")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or [n for n, c in CALLS.items() if not c.get("needs_input")]
    unknown = [n for n in names if n not in CALLS]
    if unknown:
        sys.exit(f"Unknown API {{unknown}}. Choose from: {{', '.join(CALLS)}}")
    try:
        main(names)
    except (requests.RequestException, RuntimeError) as error:
        sys.exit(str(error))
'''


# -- 3. asyncio + httpx ---------------------------------------------------------------------------
def async_example(brand, slugs, pages, specs):
    return f'''{header(brand, "asyncio + httpx", slugs, pages, ["python examples/async_example.py", f"python examples/async_example.py {slugs[0]}"])}
import asyncio
import json
import os
import re
import sys

import httpx

API_KEY = os.environ.get("DATAGURU_API_KEY") or sys.exit("Set DATAGURU_API_KEY (https://dashboard.dataguru.cc)")
CONCURRENCY = 4  # requests in flight at once; stay within your plan's rate limit

{NEEDS_INPUT_NOTE}CALLS = {calls_block(slugs, pages, specs)}


class Runner:
    """Runs APIs concurrently. A detail API waits for the search it depends on; each call runs once."""

    def __init__(self, client):
        self.client = client
        self.limit = asyncio.Semaphore(CONCURRENCY)
        self.tasks = {{}}

    def run(self, name):
        if name not in self.tasks:
            self.tasks[name] = asyncio.ensure_future(self._run(name))
        return self.tasks[name]

    async def _run(self, name):
        call = CALLS[name]
        query, body = dict(call["query"]), dict(call["body"])
        if "from" in call:
            src = call["from"]
            match = re.search(src["match"], json.dumps(await self.run(src["api"])))
            if not match:
                raise RuntimeError(f"No URL found in the {{src['api']}} results")
            (query if src["param"] in query else body)[src["param"]] = match.group(0)
        async with self.limit:
            response = await self.client.request(
                call["method"], call["url"], params=query or None,
                json=body if call["method"] != "GET" else None,
            )
        data = response.json()
        if response.status_code >= 400 or data.get("success") is False:
            error = data.get("error") or {{}}
            raise RuntimeError(f"{{name}}: HTTP {{response.status_code}} {{error.get('code')}}: {{error.get('message')}}")
        return data


async def main(names):
    headers = {{"Authorization": f"Api-Key {{API_KEY}}"}}
    async with httpx.AsyncClient(headers=headers, timeout=300) as client:
        runner = Runner(client)
        results = await asyncio.gather(*(runner.run(n) for n in names), return_exceptions=True)
    for name, data in zip(names, results):
        print(f"== {{CALLS[name]['name']}} ({{name}})")
        print(data if isinstance(data, Exception) else json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or [n for n, c in CALLS.items() if not c.get("needs_input")]
    unknown = [n for n in names if n not in CALLS]
    if unknown:
        sys.exit(f"Unknown API {{unknown}}. Choose from: {{', '.join(CALLS)}}")
    asyncio.run(main(names))
'''


# -- 4. Scrapy ----------------------------------------------------------------------------------
def scrapy_example(brand, slugs, pages, specs):
    spider = slugify(brand).replace("-", "_")
    return f'''{header(brand, "Scrapy spider", slugs, pages, [f"scrapy runspider examples/scrapy_spider.py -O {slugify(brand)}.json", f"scrapy runspider examples/scrapy_spider.py -a apis={slugs[0]} -O {slugify(brand)}.json"])}
import json
import os
import re
from urllib.parse import urlencode

import scrapy

{NEEDS_INPUT_NOTE}CALLS = {calls_block(slugs, pages, specs)}


class {("Ali" if spider[0].isdigit() else "") + spider.title().replace("_", "")}Spider(scrapy.Spider):
    """Each DataGuru call is one Scrapy request; detail APIs are requested from the search callback."""

    name = "{("ali" if spider[0].isdigit() else "") + spider}"
    custom_settings = {{
        "CONCURRENT_REQUESTS": 4,
        "DOWNLOAD_TIMEOUT": 300,      # some sites take a while to scrape
        "RETRY_ENABLED": False,       # a retried request could be billed twice
        "HTTPERROR_ALLOW_ALL": True,  # errors come back as JSON; parse() reports them
        "ROBOTSTXT_OBEY": False,      # requests go to api.dataguru.cc, not the website itself
    }}

    def __init__(self, apis=None, **kwargs):
        super().__init__(**kwargs)
        self.api_key = os.environ.get("DATAGURU_API_KEY")
        if not self.api_key:
            raise ValueError("Set DATAGURU_API_KEY (https://dashboard.dataguru.cc)")
        self.wanted = apis.split(",") if apis else [n for n, c in CALLS.items() if not c.get("needs_input")]
        unknown = [n for n in self.wanted if n not in CALLS]
        if unknown:
            raise ValueError(f"Unknown API {{unknown}}. Choose from: {{', '.join(CALLS)}}")

    def request_for(self, name, value=None):
        call = CALLS[name]
        query, body = dict(call["query"]), dict(call["body"])
        if value is not None:
            param = call["from"]["param"]
            (query if param in query else body)[param] = value
        url = call["url"] + ("?" + urlencode(query) if query else "")
        headers = {{"Authorization": f"Api-Key {{self.api_key}}"}}
        if call["method"] == "GET":
            return scrapy.Request(url, headers=headers, callback=self.parse, cb_kwargs={{"name": name}})
        return scrapy.http.JsonRequest(url, data=body, method=call["method"], headers=headers,
                                       callback=self.parse, cb_kwargs={{"name": name}})

    async def start(self):  # Scrapy 2.13+
        for request in self.start_requests():
            yield request

    def start_requests(self):  # older Scrapy
        # Detail APIs need a URL from their search first; request the search instead.
        needed = dict.fromkeys(CALLS[n]["from"]["api"] if "from" in CALLS[n] else n for n in self.wanted)
        for name in needed:
            yield self.request_for(name)

    def parse(self, response, name):
        data = json.loads(response.text)
        if response.status >= 400 or data.get("success") is False:
            self.logger.error("%s failed: %s", name, data.get("error"))
            return
        if name in self.wanted:
            yield {{"api": name, "data": data}}
        # Feed the first matching URL into each detail API that depends on this one.
        for detail, call in CALLS.items():
            if call.get("from", {{}}).get("api") == name and detail in self.wanted:
                match = re.search(call["from"]["match"], json.dumps(data))
                if match:
                    yield self.request_for(detail, match.group(0))
                else:
                    self.logger.warning("No URL for %s in the %s results", detail, name)
'''


# -- README ---------------------------------------------------------------------------------------
def params_table(page):
    if not page["parameters"]:
        return "No parameters."
    rows = ["| Parameter | Type | Required | Description |", "| --- | --- | --- | --- |"]
    for p in page["parameters"]:
        d = oneline(p["description"]).replace("|", "\\|")
        if p.get("default_value") not in (None, "") and "default" not in d.lower():
            d += f" Default: `{p['default_value']}`."
        if p.get("allowed_values"):
            d += " Allowed: " + ", ".join(f"`{v}`" for v in p["allowed_values"]) + "."
        rows.append(f"| `{p['name']}` | {p['data_type']} | {'yes' if p['required'] else 'no'} | {d} |")
    return "\n".join(rows)


def curl(page, spec):
    params = dict(spec.get("params") or {})
    if spec.get("chain"):
        params = {spec["chain"]["param"]: "URL_FROM_SEARCH"}
    q = {k: v for k, v in params.items() if location(page, k) == "query"}
    b = {k: v for k, v in params.items() if location(page, k) == "body"}
    url = page["endpoint_url"] + ("?" + urlencode(q) if q else "")
    if page["http_method"] == "GET":
        return f'curl "{url}" \\\n  -H "Authorization: Api-Key $DATAGURU_API_KEY"'
    body = json.dumps(b, ensure_ascii=False).replace("'", "'\\''")
    return (f'curl -X {page["http_method"]} "{url}" \\\n  -H "Authorization: Api-Key $DATAGURU_API_KEY" \\\n'
            f'  -H "Content-Type: application/json" \\\n  -d \'{body}\'')


def readme(brand, repo, slugs, pages, specs, all_repos):
    n = len(slugs)
    names = [pages[s]["name"] for s in slugs]
    listing = names[0] if n == 1 else ", ".join(names[:-1]) + " and " + names[-1]
    cheapest = min(pages[s]["pricing"]["customer_price"] for s in slugs)
    free = pages[slugs[0]]["free_balance"]
    table = ["| API | What it returns | Price | Page |", "| --- | --- | --- | --- |"]
    for s in slugs:
        p = pages[s]
        table.append(f"| [{p['name']}](#{slugify(p['name'])}) | {oneline(p['subtitle']).replace('|', '/')} | "
                     f"${p['pricing']['customer_price']:g} | [{SITE}/apis/{s}/]({SITE}/apis/{s}/) |")
    sections = []
    for s in slugs:
        p, spec = pages[s], specs[s]
        chain = ""
        if spec.get("chain"):
            c = spec["chain"]
            chain = (f"\nThe examples find the `{c['param']}` with [{pages[c['api']]['name']}](#{slugify(pages[c['api']]['name'])}) "
                     "first, then pass it to this API. Both calls are billed.\n")
        if spec.get("placeholder"):
            chain += "\nThis API needs a real input value: replace the placeholder in the examples, then run it by name.\n"
        fields = (", ".join(f"`{f}`" for f in p["response_fields"]) + ", plus `_metadata`") if p["response_fields"] else "See the schema below."
        sections.append(f"""### {p['name']}

{oneline(p['subtitle'])}

- Endpoint: `{p['http_method']} {p['endpoint_url']}`
- Price: {price(p)}
- Rate limit: {p['limits']['requests_per_minute']} requests/minute
- Page and live playground: {SITE}/apis/{s}/
- Documentation: {SITE}/documentation/{p.get('docs_slug') or s}/
{chain}
{params_table(p)}

**Response fields:** {fields}

```bash
{curl(p, spec)}
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{p['sample_response']}
```

</details>
""")
    others = [r for r in all_repos if r[1] != repo]
    more = ", ".join(f"[{b}]({ORG}/{r})" for b, r in others)
    first = slugs[0]
    return f"""# {brand} Scraper API

Scrape {brand} with a JSON API. This repo has working Python examples for DataGuru's {brand} scraper API{'s' if n > 1 else ''}: {listing}.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from ${cheapest:g} per request, out of a prepaid balance: no subscription. New accounts get ${free:.2f} of free credit.

## {brand} APIs

{chr(10).join(table)}

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone {ORG}/{repo}.git
cd {repo}
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py {first}
```

## Examples

Every example covers all {n} {brand} API{'s' if n > 1 else ''}. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK]({SDK_REPO}) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O {slugify(brand)}.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{{"success": false, "error": {{"code", "message", "request_id"}}}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

{chr(10).join(sections)}
## More

- Python SDK and examples for all DataGuru APIs: [{SDK_REPO.replace('https://', '')}]({SDK_REPO}) ([docs]({SDK_DOCS}))
- Every API, with a live playground: [{SITE}/apis/]({SITE}/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [{SITE}/mcp/]({SITE}/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [{SITE}/documentation/]({SITE}/documentation/)
- Other scraper APIs: {more}

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service]({SITE}/terms/).
"""


MIT = """MIT License

Copyright (c) 2026 {holder}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

WORKFLOW = """name: Check
on:
  push:
    branches: [main]
  pull_request:
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: astral-sh/setup-uv@v6
        with:
          python-version: "3.12"
          activate-environment: true
      - run: uv pip install -r requirements.txt
      - name: Examples compile and start
        env:
          DATAGURU_API_KEY: not-a-real-key
        run: |
          python -m compileall -q examples
          for f in sdk_example requests_example async_example; do
            python examples/$f.py not-an-api 2>&1 | grep -q "Unknown API" || { echo "$f failed"; exit 1; }
          done
          scrapy runspider examples/scrapy_spider.py -a apis=not-an-api 2>&1 | grep -q "Unknown API" || { echo "scrapy failed"; exit 1; }
"""


def main(sdk_checkout, out_dir):
    specs = json.loads((Path(sdk_checkout) / "examples" / "params.json").read_text())
    out = Path(out_dir)
    cache = out.parent / "pages.json"
    if cache.exists():
        pages = json.loads(cache.read_text())
    else:
        with ThreadPoolExecutor(6) as ex:
            pages = {p["slug"]: p for p in ex.map(lambda s: fetch(CATALOG + s + "/"), specs)}
        cache.write_text(json.dumps(pages))
    groups = {}
    for slug, spec in specs.items():
        brand = GROUP.get(spec["brand"], spec["brand"])
        if spec["brand"] in EXCLUDE:
            continue
        groups.setdefault(brand, []).append(slug)
    repos = sorted(((b, f"{REPO_NAME.get(b, slugify(b))}-scraper-api") for b in groups), key=lambda x: x[0].lower())
    if out.exists():
        shutil.rmtree(out)
    meta = []
    for brand, repo in repos:
        # Search APIs first, then the detail APIs that use them; otherwise by name.
        slugs = sorted(groups[brand], key=lambda s: ("chain" in specs[s], specs[s].get("placeholder", False), pages[s]["name"]))
        d = out / repo
        (d / "examples").mkdir(parents=True)
        (d / ".github" / "workflows").mkdir(parents=True)
        (d / "README.md").write_text(readme(brand, repo, slugs, pages, specs, repos))
        (d / "LICENSE").write_text(MIT.format(holder=LICENSE_HOLDER))
        (d / "requirements.txt").write_text("dataguru-sdk>=0.1.2\nrequests>=2.28\nhttpx>=0.24\nscrapy>=2.11\n")
        (d / ".gitignore").write_text("__pycache__/\n*.pyc\n.venv/\noutput/\n*.json\n!examples/*.json\n.env\n")
        (d / ".github" / "workflows" / "check.yml").write_text(WORKFLOW)
        (d / "examples" / "sdk_example.py").write_text(sdk_example(brand, slugs, pages, specs))
        (d / "examples" / "requests_example.py").write_text(requests_example(brand, slugs, pages, specs))
        (d / "examples" / "async_example.py").write_text(async_example(brand, slugs, pages, specs))
        (d / "examples" / "scrapy_spider.py").write_text(scrapy_example(brand, slugs, pages, specs))
        names = [pages[s]["name"] for s in slugs]
        desc = (f"{brand} scraper API: {', '.join(names)} as clean JSON. Python examples with requests, "
                f"Scrapy, asyncio and the DataGuru SDK.")
        if len(desc) > 340:
            desc = f"{brand} scraper API: {len(names)} {brand} APIs as clean JSON. Python examples with requests, Scrapy, asyncio and the DataGuru SDK."
        tb = slugify(REPO_NAME.get(brand, brand))
        meta.append({"repo": repo, "brand": brand, "apis": slugs, "description": desc,
                     "homepage": f"{SITE}/apis/{slugs[0]}/",
                     "topics": sorted({f"{tb}-scraper", f"{tb}-api", "web-scraping", "scraper-api", "python",
                                       "scrapy", "asyncio", "json-api", "dataguru"})})
    (out.parent / "repos.json").write_text(json.dumps(meta, indent=1))
    print(f"{len(meta)} repos, {sum(len(m['apis']) for m in meta)} APIs")


if __name__ == "__main__":
    main(*sys.argv[1:3])
