"""Kayak Stay Details API example.

Retrieve hotel rooms, amenities, guest reviews, nearby attractions, and policies from Kayak.

API page: https://dataguru.cc/apis/kayak-stay-details/
Price:    $0.0006 per successful request ($0.60 per 1,000)
          This example also runs kayak-stays-search first to find a URL, billed separately.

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
        # 1. Find a URL with Kayak Stays Search.
        search = dg.call(
            "kayak-stays-search",
            location="New York",
        )
        url = first_url(search, r"https://www\.kayak\.com/[\w%./?=&~-]+\.ksp")

        # 2. Get the full details for it.
        data = dg.call(
            "kayak-stay-details",
            hotel_url=url,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
