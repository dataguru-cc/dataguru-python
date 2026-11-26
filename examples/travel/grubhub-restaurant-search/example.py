"""Grubhub Restaurant Search API example.

Find Grubhub restaurants delivering to (or offering pickup near) a US address or coordinates,
optionally for a cuisine, dish or name, with ratings, price level, cuisines, address,
coordinates, distance, delivery time, fees and order minimum.

API page: https://dataguru.cc/apis/grubhub-restaurant-search/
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
            "grubhub-restaurant-search",
            query="pizza",
            address="New York, NY",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
