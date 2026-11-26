"""Builds docs/index.md and mkdocs.yml from README.md and the generated API pages (run after generate_examples.py)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/dataguru-cc/dataguru-python/tree/main/"

readme = (ROOT / "README.md").read_text()
readme = re.sub(r"\n\[!\[PyPI\].*\n", "\n", readme)  # badges render poorly in MkDocs
# Relative links point into the repository; make them absolute for the docs site.
readme = re.sub(r"\]\(((?:examples|scripts)/[^)]*)\)", lambda m: f"]({REPO}{m.group(1)})", readme)
(ROOT / "docs" / "index.md").write_text(readme)

nav = (ROOT / "docs" / "nav_apis.yml").read_text()
(ROOT / "mkdocs.yml").write_text(f"""site_name: DataGuru Python SDK
site_url: https://dataguru-python.readthedocs.io/
site_description: Official Python client and runnable examples for DataGuru's web data APIs.
repo_url: https://github.com/dataguru-cc/dataguru-python
repo_name: dataguru-cc/dataguru-python
edit_uri: ""
theme:
  name: material
  features:
    - content.code.copy
    - navigation.sections
markdown_extensions:
  - tables
  - admonition
  - pymdownx.highlight
  - pymdownx.superfences
extra:
  homepage: https://dataguru.cc
nav:
  - Home: index.md
  - API examples:
{nav}""")
print("docs/index.md and mkdocs.yml written")
