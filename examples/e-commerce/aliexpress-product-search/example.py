"""AliExpress Product Search API example.

Search AliExpress by keyword and get matching products with titles, prices, discounts, ratings,
units sold, images, and shipping details.

API page: https://dataguru.cc/apis/aliexpress-product-search/
Price:    $0.0018 per successful request ($1.80 per 1,000)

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
            "aliexpress-product-search",
            query="bluetooth headphones",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
