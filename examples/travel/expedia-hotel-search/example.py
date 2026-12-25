"""Expedia Hotel Search API example.

Search Expedia for a destination and stay dates and get matching properties with nightly and
total prices, guest ratings, review counts, neighborhoods, amenity highlights, refund options
and photos.

API page: https://dataguru.cc/apis/expedia-hotel-search/
Price:    $0.053 per successful request ($53.00 per 1,000)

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
            "expedia-hotel-search",
            query="Singapore",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
