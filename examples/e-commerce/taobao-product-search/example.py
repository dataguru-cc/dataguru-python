"""Taobao Product Search API example.

Search Taobao and Tmall by keyword or catalogue search URL and get the first 20 products with
full titles, prices, ratings, shop names, images, and catalogue URLs. Chinese keywords give the
best coverage; a keyword without a page in the public catalogue returns an empty list.

API page: https://dataguru.cc/apis/taobao-product-search/
Price:    $0.0007 per successful request ($0.70 per 1,000)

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
            "taobao-product-search",
            query="蓝牙耳机",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
