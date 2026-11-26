"""Resy Restaurant Details API example.

Get a Resy restaurant from its URL, including cuisine, price band, rating, descriptions and
booking notes, address and coordinates, phone, website, social links, party sizes, guides it
features in, photos and the open reservation times for a date and party size.

API page: https://dataguru.cc/apis/resy-restaurant-details/
Price:    $0.0022 per successful request ($2.20 per 1,000)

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
            "resy-restaurant-details",
            restaurant_url="https://resy.com/cities/new-york-ny/venues/crazy-pizza",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
