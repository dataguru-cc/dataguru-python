"""Shopee Product Search API example.

Search Shopee products by keyword across Southeast Asia and global regional markets (Singapore,
Malaysia, Philippines, etc.) and get items with titles, prices, ratings, discount rates, seller
locations, and high-resolution images.

API page: https://dataguru.cc/apis/shopee-product-search/
Price:    $0.0012 per successful request ($1.20 per 1,000)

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
            "shopee-product-search",
            query="wireless earbuds",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
