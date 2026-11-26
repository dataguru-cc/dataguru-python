"""Mercado Libre Product Details API example.

Get product details from a Mercado Libre product URL, including price and discount,
installments, ratings, seller reputation, stock, specifications, variations, images and
description.

API page: https://dataguru.cc/apis/mercadolibre-product-details/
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
            "mercadolibre-product-details",
            product_url="https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-lavanda-distribuidor-autorizado/p/MLA1055308835",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
