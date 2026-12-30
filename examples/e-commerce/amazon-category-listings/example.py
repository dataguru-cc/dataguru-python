"""Amazon Category Listings API example.

List the products Amazon features on a category page from a browse node id or category URL, with
ASINs, titles, prices, ratings, images and product URLs.

API page: https://dataguru.cc/apis/amazon-category-listings/
Price:    $0.0008 per successful request ($0.80 per 1,000)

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
            "amazon-category-listings",
            category="172282",
            limit=10,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
