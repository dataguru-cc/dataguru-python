"""Best Buy Product Details API example.

Get product details from a BestBuy.com product URL, including price, ratings, specifications,
images and availability.

API page: https://dataguru.cc/apis/bestbuy-product-details/
Price:    $0.02 per successful request ($20.00 per 1,000)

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
            "bestbuy-product-details",
            product_url="https://www.bestbuy.com/product/apple-airpods-4-white/JJGCQ83JQ5",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
