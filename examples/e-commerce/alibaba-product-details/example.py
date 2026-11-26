"""Alibaba Product Details API example.

Get product details from an Alibaba product URL, including quantity-based prices, minimum order,
specifications, purchase options, images and supplier information.

API page: https://dataguru.cc/apis/alibaba-product-details/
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
            "alibaba-product-details",
            product_url="https://www.alibaba.com/product-detail/Us-Warehouse-Direct-Sales-Noise-Cancelling_1602004873313.html",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
