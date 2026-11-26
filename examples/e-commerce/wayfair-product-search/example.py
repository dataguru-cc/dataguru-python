"""Wayfair Product Search API example.

Search Wayfair.com by keyword and get matching products with titles, brands, prices, ratings,
review counts, images, and delivery details.

API page: https://dataguru.cc/apis/wayfair-product-search/
Price:    $0.0032 per successful request ($3.20 per 1,000)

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
            "wayfair-product-search",
            query="blue velvet armchair",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
