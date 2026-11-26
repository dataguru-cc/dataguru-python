"""Etsy Product Details API example.

Get listing details from an Etsy product URL, including price and discount, stock, variations,
ratings and reviews, shipping, materials, images, description and shop information.

API page: https://dataguru.cc/apis/etsy-product-details/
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
            "etsy-product-details",
            product_url="https://www.etsy.com/listing/1301860928/personalized-leather-duffle-bag-handmade",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
