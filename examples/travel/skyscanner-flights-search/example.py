"""Skyscanner Flight Search API example.

Search flights between origin and destination on Skyscanner with prices, route statistics,
airlines, and schedules.

API page: https://dataguru.cc/apis/skyscanner-flights-search/
Price:    $0.0014 per successful request ($1.40 per 1,000)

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
            "skyscanner-flights-search",
            destination="JFK",
            origin="DXB",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
