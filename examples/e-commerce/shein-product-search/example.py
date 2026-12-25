"""SHEIN Product Search API example.

Search SHEIN products by keyword and get titles, prices, ratings, categories, images, and
product URLs.

API page: https://dataguru.cc/apis/shein-product-search/
Price:    $0.0015 per successful request ($1.50 per 1,000)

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
            "shein-product-search",
            query="dress",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
