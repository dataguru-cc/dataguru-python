"""SHEIN Product Details API example.

Get SHEIN product details including price, brand, images, variants, specifications, ratings, and
breadcrumbs from a product URL or goods id.

API page: https://dataguru.cc/apis/shein-product-details/
Price:    $0.0053 per successful request ($5.30 per 1,000)
          This example also runs shein-product-search first to find a URL, billed separately.

Run:
    pip install dataguru-sdk
    export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
    python example.py
"""
import json
import re
import sys

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        sys.exit("No matching URL in the search results. Try another search.")
    return match.group(0)


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        # 1. Find a URL with SHEIN Product Search.
        search = dg.call(
            "shein-product-search",
            query="dress",
        )
        url = first_url(search, r"https?://[^"\s]*(?:shein\.com/.*-p-\d+\.html)[^"\s]*")

        # 2. Get the full details for it.
        data = dg.call(
            "shein-product-details",
            product_url=url,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
