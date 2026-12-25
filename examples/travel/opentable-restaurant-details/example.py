"""OpenTable Restaurant Details API example.

Get an OpenTable restaurant from its URL, including cuisine, price band, detailed diner ratings,
review summary, recent reviews, address and coordinates, contact details, hours, dress code,
amenities, menus, experiences, popular dishes, photos, private dining and FAQs.

API page: https://dataguru.cc/apis/opentable-restaurant-details/
Price:    $0.0047 per successful request ($4.70 per 1,000)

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
            "opentable-restaurant-details",
            restaurant_url="https://www.opentable.com/r/the-original-ivy-west-end-london",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
