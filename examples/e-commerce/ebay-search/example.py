"""eBay Search API example.

Scrape eBay search results including listings, prices, conditions, filters, categories, related
searches, and pagination. Accepts a keyword or an eBay search or category browse URL.

API page: https://dataguru.cc/apis/ebay-search/
Price:    $0.027 per successful request ($27.00 per 1,000)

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
            "ebay-search",
            query="macbook pro",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
