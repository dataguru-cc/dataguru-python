"""Taobao Shop Listings API example.

Get a Taobao or Tmall shop profile and its catalogue products from a shop id or shop URL,
including shop scores, titles, prices, and item URLs.

API page: https://dataguru.cc/apis/taobao-shop-listings/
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
            "taobao-shop-listings",
            shop="235362957",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
