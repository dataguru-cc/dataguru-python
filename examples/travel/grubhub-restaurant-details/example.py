"""Grubhub Restaurant Details API example.

Get a Grubhub restaurant from its URL, including cuisines, rating and rating breakdown, price
level, address and coordinates, phone, delivery and pickup hours, fees and order minimum, the
full menu with prices and photos, and recent customer reviews.

API page: https://dataguru.cc/apis/grubhub-restaurant-details/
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
            "grubhub-restaurant-details",
            restaurant_url="https://www.grubhub.com/restaurant/joes-pizza-the-greenwich-village-institution-124-fulton-st-new-york/1090397",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
