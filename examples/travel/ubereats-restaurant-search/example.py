"""Uber Eats Restaurant Search API example.

Search Uber Eats restaurants and shops for a cuisine, dish or name at a US address or city, with
ratings, review counts, delivery time estimates, open status, badges, coordinates and images.

API page: https://dataguru.cc/apis/ubereats-restaurant-search/
Price:    $0.0012 per successful request ($1.20 per 1,000)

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
            "ubereats-restaurant-search",
            address="1 Market St, San Francisco, CA",
            query="pizza",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
