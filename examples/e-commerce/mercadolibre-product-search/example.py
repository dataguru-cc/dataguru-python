"""Mercado Libre Product Search API example.

Search Mercado Libre by keyword in a Latin American country and get matching listings with
titles, prices in local currency, discounts, installments, ratings, sellers, shipping and
images.

API page: https://dataguru.cc/apis/mercadolibre-product-search/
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
        data = dg.call(
            "mercadolibre-product-search",
            query="iphone",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
