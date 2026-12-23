"""Yelp Business Search API example.

Search local businesses and restaurants on Yelp by keyword and location, extracting names,
ratings, review counts, price tiers, categories, status, snippets and photos from the first page
of results.

API page: https://dataguru.cc/apis/yelp-search/
Price:    $0.012 per successful request ($12.00 per 1,000)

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
            "yelp-search",
            query="pizza",
            location="New York, NY",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
