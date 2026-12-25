"""Skyscanner Car Service & Airport Transfers API example.

Scrape airport car hire, pick-and-drop transfer options, vehicle models, daily rental rates, and
providers from Skyscanner.

API page: https://dataguru.cc/apis/skyscanner-car-service/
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
            "skyscanner-car-service",
            location="JFK",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
