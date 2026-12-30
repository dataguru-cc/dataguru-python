"""Taobao Category Listings API example.

List Taobao and Tmall products in a catalogue category from a category id or category URL, with
titles, prices, ratings, shop names, and item URLs.

API page: https://dataguru.cc/apis/taobao-category-listings/
Price:    $0.0005 per successful request ($0.50 per 1,000)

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
            "taobao-category-listings",
            category="50043364",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
