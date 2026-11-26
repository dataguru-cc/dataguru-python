"""Trulia Property Details API example.

Extract home details, price, beds, baths, local crime stats, schools, and neighborhood reviews
from Trulia.

API page: https://dataguru.cc/apis/trulia-property-details/
Price:    $0.0022 per successful request ($2.20 per 1,000)
          This example also runs trulia-search first to find a URL, billed separately.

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
        # 1. Find a URL with Trulia Real Estate Search.
        search = dg.call(
            "trulia-search",
            query="Austin, TX",
        )
        url = first_url(search, r"https://www\.trulia\.com/home/[\w%./?=&~-]+")

        # 2. Get the full details for it.
        data = dg.call(
            "trulia-property-details",
            target=url,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
