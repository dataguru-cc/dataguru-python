"""CoinGecko Coin Details API example.

Get a cryptocurrency's details from its CoinGecko page, including price, rank, market cap,
volume, price changes from 1h to 1y, 24h and all-time highs and lows, supply, contract
addresses, links, categories and description.

API page: https://dataguru.cc/apis/coingecko-coin-details/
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
            "coingecko-coin-details",
            coin_url="https://www.coingecko.com/en/coins/bitcoin",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
