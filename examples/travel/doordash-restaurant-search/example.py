"""DoorDash Restaurant Search API example.

Find top DoorDash restaurants delivering in a US city, optionally for a cuisine, dish or name,
with ratings, review counts, price level, categories, address, coordinates, delivery time and
fee, popular dishes with prices and recent reviews.

API page: https://dataguru.cc/apis/doordash-restaurant-search/
Price:    $0.0012 per successful request ($1.20 per 1,000)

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
            "doordash-restaurant-search",
            city="San Francisco, CA",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
