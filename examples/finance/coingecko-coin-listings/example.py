"""CoinGecko Coin Listings API example.

Get CoinGecko's ranked cryptocurrency list, optionally for one category, with each coin's price,
market cap, 24h volume, supply, all-time high and low and 1h/24h/7d/30d/1y price changes in your
chosen currency.

API page: https://dataguru.cc/apis/coingecko-coin-listings/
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
        data = dg.call("coingecko-coin-listings")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
