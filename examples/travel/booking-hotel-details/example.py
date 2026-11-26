"""Booking.com Hotel Details API example.

Get a Booking.com property from its URL, including description, address, star rating, review
scores and featured reviews, facilities, house rules, photos, room types and, for given dates,
the available offers with prices.

API page: https://dataguru.cc/apis/booking-hotel-details/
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
            "booking-hotel-details",
            hotel_url="https://www.booking.com/hotel/sg/marina-bay-sands.html",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
