"""Etsy Product Search API example.

Search Etsy by keyword and get matching listings with titles, prices and discounts, shop names
and ratings, badges, free-shipping flags and images.

API page: https://dataguru.cc/apis/etsy-product-search/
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
            "etsy-product-search",
            query="leather duffle bag",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
