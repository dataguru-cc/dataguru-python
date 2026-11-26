"""Resy Restaurant Search API example.

Search Resy restaurants in a city, optionally by cuisine, name or keyword, and get matching
restaurants with cuisine, price band, ratings, neighborhood, coordinates, phone, photos and the
open reservation times for a date and party size.

API page: https://dataguru.cc/apis/resy-restaurant-search/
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
            "resy-restaurant-search",
            query="pizza",
            city="new-york-ny",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
