"""Google Scholar Article Search API example.

Search Google Scholar by keyword and get matching articles, books and citations with authors and
their profile ids, publication venue, year, snippet, citation count, related and version links,
and full-text PDF/HTML links.

API page: https://dataguru.cc/apis/googlescholar-article-search/
Price:    $0.02 per successful request ($20.00 per 1,000)

Run:
    pip install dataguru-sdk
    export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
    python example.py
"""
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "googlescholar-article-search",
            query="attention is all you need",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
