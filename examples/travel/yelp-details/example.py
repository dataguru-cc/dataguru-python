"""Yelp Business & Restaurant Details API example.

Extract full Yelp business details including address, coordinates, phone, website, menu link,
hours, categories, price range, amenities, and photos.

API page: https://dataguru.cc/apis/yelp-details/
Price:    $0.0015 per successful request ($1.50 per 1,000)
          This example also runs yelp-search first to find a URL, billed separately.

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
        # 1. Find a URL with Yelp Business Search.
        search = dg.call(
            "yelp-search",
            query="pizza",
            location="New York, NY",
        )
        url = first_url(search, r"https?://[^"\s]*(?:yelp\.com/biz/[^?"]+)[^"\s]*")

        # 2. Get the full details for it.
        data = dg.call(
            "yelp-details",
            target=url,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
