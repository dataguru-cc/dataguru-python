"""Investing.com Stock Details API example.

Get a stock's quote from its Investing.com page, including price, change, volume, market cap,
key ratios, company profile, earnings, analyst consensus, technical summary and dividends.

API page: https://dataguru.cc/apis/investing-stock-details/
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
            "investing-stock-details",
            stock_url="https://www.investing.com/equities/apple-computer-inc",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
