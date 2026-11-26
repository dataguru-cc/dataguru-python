"""1688 Product Details API example.

Get maximum detailed wholesale product data from a 1688.com offer URL including tiered wholesale
price ladders, MOQ, full specifications, SKU variation matrix, supplier profile, and high-res
media gallery.

API page: https://dataguru.cc/apis/1688-product-details/
Price:    $0.0022 per successful request ($2.20 per 1,000)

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
            "1688-product-details",
            product_url="https://detail.1688.com/offer/940552377308.html",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
