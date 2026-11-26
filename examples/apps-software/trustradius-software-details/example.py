"""TrustRadius Software Details API example.

Get a software product's TrustRadius profile and reviews from its URL, including score, rating
and review counts, star distribution, vendor, categories, review insights with pros and cons,
reviewer breakdowns, installations by industry and a page of reviews with reviewer details.

API page: https://dataguru.cc/apis/trustradius-software-details/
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
            "trustradius-software-details",
            product_url="https://www.trustradius.com/products/hubspot-crm/reviews",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
