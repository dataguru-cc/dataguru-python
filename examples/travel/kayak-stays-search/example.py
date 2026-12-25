"""Kayak Stays Search API example.

Search hotels and stays, nightly rates, ratings, filters, and seasonal prices on Kayak.

API page: https://dataguru.cc/apis/kayak-stays-search/
Price:    $0.0007 per successful request ($0.70 per 1,000)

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
            "kayak-stays-search",
            location="New York",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
