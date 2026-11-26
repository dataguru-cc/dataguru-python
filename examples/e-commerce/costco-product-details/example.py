"""Costco Product Details API example.

Get product details from a Costco.com product URL, including price, ratings, features,
specifications and images.

API page: https://dataguru.cc/apis/costco-product-details/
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
            "costco-product-details",
            product_url="https://www.costco.com/p/-/costco-shop-card/10024438",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
