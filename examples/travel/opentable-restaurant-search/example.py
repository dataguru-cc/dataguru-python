"""OpenTable Restaurant Search API example.

Search OpenTable restaurants by cuisine, name or keyword in a city and get matching restaurants
with cuisine, price band, diner ratings, review counts, neighborhood, address, coordinates,
phone, photos and takeout options.

API page: https://dataguru.cc/apis/opentable-restaurant-search/
Price:    $0.02 per successful request ($20.00 per 1,000)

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
            "opentable-restaurant-search",
            query="italian new york",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
