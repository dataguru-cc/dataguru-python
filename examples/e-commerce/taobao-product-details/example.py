"""Taobao Product Details API example.

Get Taobao or Tmall product details from a catalogue item URL or item key, including price, main
image, shop scores, location, breadcrumbs, and a sample review. The site often shortens the
title here; the search and listing endpoints return it in full.

API page: https://dataguru.cc/apis/taobao-product-details/
Price:    $0.0005 per successful request ($0.50 per 1,000)
          This example also runs taobao-product-search first to find a URL, billed separately.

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
        # 1. Find a URL with Taobao Product Search.
        search = dg.call(
            "taobao-product-search",
            query="蓝牙耳机",
            limit=10,
        )
        url = first_url(search, r"https?://[\w%./?=&~:+#-]*(?:taobao\.com/list/item/[\w+=]+\.htm)[\w%./?=&~:+#-]*")

        # 2. Get the full details for it.
        data = dg.call(
            "taobao-product-details",
            product_url=url,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
