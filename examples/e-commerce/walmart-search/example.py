"""Walmart Search API example.

Search Walmart by keyword or search URL and get matching products, seller details, ratings and
reviews.

API page: https://dataguru.cc/apis/walmart-search/
Price:    $0.0018 per successful request ($1.80 per 1,000)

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
            "walmart-search",
            query="https://www.walmart.com/search?q=air+fryer",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
