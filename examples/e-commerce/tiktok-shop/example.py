"""TikTok Shop API example.

Scrape TikTok Shop product details, sale price, sales count, creator commission rate and seller
profile.

API page: https://dataguru.cc/apis/tiktok-shop/
Price:    $0.0009 per successful request ($0.90 per 1,000)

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
        # Replace the example value with a real one before running.
        data = dg.call(
            "tiktok-shop",
            product_url="https://shop.tiktok.com/view/product/<product-id>",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
