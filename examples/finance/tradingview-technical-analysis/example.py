"""TradingView Technical & Fundamental Analysis API example.

Scrape technical indicator summaries (RSI, MACD, Moving Averages), author opinions, bull vs.
bear arguments, and earnings call transcripts with executive speaker labels.

API page: https://dataguru.cc/apis/tradingview-technical-analysis/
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
            "tradingview-technical-analysis",
            target="NASDAQ-AAPL",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
