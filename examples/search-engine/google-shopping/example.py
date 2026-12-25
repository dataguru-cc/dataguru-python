"""Google Shopping API example.

Search Google Shopping for products, prices, merchants, ratings, reviews, and stock
availability.

API page: https://dataguru.cc/apis/google-shopping/
Price:    $0.0021 per successful request ($2.10 per 1,000)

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
            "google-shopping",
            query="Sony WH-1000XM5",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
