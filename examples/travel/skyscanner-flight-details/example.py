"""Skyscanner Flight Details API example.

Retrieve detailed flight itineraries, route duration, direct operating airlines, and airline
contact details on Skyscanner.

API page: https://dataguru.cc/apis/skyscanner-flight-details/
Price:    $0.0016 per successful request ($1.60 per 1,000)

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
            "skyscanner-flight-details",
            destination="LHR",
            origin="DXB",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
