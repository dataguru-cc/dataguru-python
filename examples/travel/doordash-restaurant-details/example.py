"""DoorDash Restaurant Details API example.

Get a DoorDash restaurant from its URL, including cuisine tags, rating and review count, price
level, address and coordinates, phone, website, opening and delivery hours, ordering status,
service options, photos, the full menu with prices and photos, and recent reviews.

API page: https://dataguru.cc/apis/doordash-restaurant-details/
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
            "doordash-restaurant-details",
            restaurant_url="https://www.doordash.com/store/starbelly-san-francisco-2324/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
