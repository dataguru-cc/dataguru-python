"""TripAdvisor Attraction Search API example.

Search TripAdvisor for a destination and get its ranked things to do with traveler ratings,
review counts, categories, neighborhoods, ticket prices, descriptions and photos.

API page: https://dataguru.cc/apis/tripadvisor-attraction-search/
Price:    $0.0076 per successful request ($7.60 per 1,000)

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
            "tripadvisor-attraction-search",
            query="Singapore",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
