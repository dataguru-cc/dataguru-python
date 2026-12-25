"""Hotels.com Deals API example.

Scrape discounted hotel deals, member prices, ratings, and nightly rates from Hotels.com deal
pages.

API page: https://dataguru.cc/apis/hotels-com-deals/
Price:    $0.0125 per successful request ($12.50 per 1,000)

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
        data = dg.call("hotels-com-deals")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
