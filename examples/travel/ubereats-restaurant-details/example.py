"""Uber Eats Restaurant Details API example.

Get an Uber Eats restaurant from its URL, including cuisines, rating and review count, price
level, address and coordinates, phone, opening hours, ordering status, dining modes, photos, the
full menu with prices, descriptions and photos, and recent reviews.

API page: https://dataguru.cc/apis/ubereats-restaurant-details/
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
            "ubereats-restaurant-details",
            restaurant_url="https://www.ubereats.com/store/hinodeya-ramen-union-square/UnHxySs5TfWIbyv1PN0jxw",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
