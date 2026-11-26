"""Yahoo Finance Valuation & Fundamentals API example.

Scrape valuation and fundamental metrics from Yahoo Finance including market cap,
trailing/forward P/E, EPS, dividend yield, ex-dividend date, target estimate, and beta.

API page: https://dataguru.cc/apis/yahoo-finance-valuation/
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
            "yahoo-finance-valuation",
            target="AAPL",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
