"""TripAdvisor Attraction Details API example.

Get a TripAdvisor attraction from its URL, including rating, review count, ranking, awards,
description, address and coordinates, contact details, opening hours, suggested duration, recent
reviews, tickets and tours, and nearby places.

API page: https://dataguru.cc/apis/tripadvisor-attraction-details/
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
            "tripadvisor-attraction-details",
            attraction_url="https://www.tripadvisor.com/Attraction_Review-g294265-d2149128-Reviews-Gardens_by_the_Bay-Singapore.html",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
