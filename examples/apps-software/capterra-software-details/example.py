"""Capterra Software Details API example.

Get a software product's Capterra profile from its URL, including ratings and rating breakdown,
review sentiment, pricing plans, pros and cons, features, integrations, alternatives, support
and deployment options, reviewer demographics, FAQs and recent reviews.

API page: https://dataguru.cc/apis/capterra-software-details/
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
            "capterra-software-details",
            product_url="https://www.capterra.com/p/61368/Salesforce/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
