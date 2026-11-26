"""Fiverr Gig Details API example.

Get a Fiverr gig from its URL, including description, packages with prices and delivery times,
gallery, FAQ, tags, rating breakdown, recent reviews and the seller's profile.

API page: https://dataguru.cc/apis/fiverr-gig-details/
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
            "fiverr-gig-details",
            gig_url="https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
