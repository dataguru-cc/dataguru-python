"""Rightmove Property Details API example.

Extract property details, price, tenure, council tax band, EPC rating, agent info, and
floorplans on Rightmove.

API page: https://dataguru.cc/apis/rightmove-property-details/
Price:    $0.0022 per successful request ($2.20 per 1,000)
          This example also runs rightmove-search first to find a URL, billed separately.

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
        # 1. Find a URL with Rightmove UK Property Search.
        search = dg.call(
            "rightmove-search",
            location="Manchester",
        )
        url = first_url(search, r"https://www\.rightmove\.co\.uk/properties/\d+")

        # 2. Get the full details for it.
        data = dg.call(
            "rightmove-property-details",
            target=url,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
