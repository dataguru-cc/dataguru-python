"""Seeking Alpha Stock Ideas API example.

Scrape stock ideas and investment strategies from Seeking Alpha including title, author, ticker,
stance, summary, date, and URL.

API page: https://dataguru.cc/apis/seekingalpha-stock-ideas/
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
        data = dg.call("seekingalpha-stock-ideas")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
