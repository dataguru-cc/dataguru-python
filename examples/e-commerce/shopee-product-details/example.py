"""Shopee Product Details API example.

Get detailed product data from a Shopee product URL, including title, description, all images,
variations with stock status, attributes, specifications, ratings and seller location. Prices
are not included because Shopee shows them only to logged-in shoppers, so the price fields are
usually null.

API page: https://dataguru.cc/apis/shopee-product-details/
Price:    $0.0021 per successful request ($2.10 per 1,000)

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
            "shopee-product-details",
            product_url="https://shopee.sg/🔥ready-stock🔥-Wireless-Mouse-2.4Ghz-Receiver-Optical-Adjustable-Silent-led-usb-Rechargeable-for-Laptop-notebook-鼠标-i.520130789.12815045869",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
