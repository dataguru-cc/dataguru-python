"""DirectMacro Search API example.

Search DirectMacro by keyword, part number, search URL, or category URL and get matching IT
hardware listings with SKU, price, and product URL.

API page: https://dataguru.cc/apis/directmacro-search/
Price:    $0.0008 per successful request ($0.80 per 1,000)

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
            "directmacro-search",
            query="ssd",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
