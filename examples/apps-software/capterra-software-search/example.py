"""Capterra Software Search API example.

Search Capterra by keyword or category URL and get the ranked software in the best matching
category with ratings, review counts, rating breakdowns, vendors, descriptions, pricing and free
trial flags, and related categories.

API page: https://dataguru.cc/apis/capterra-software-search/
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
            "capterra-software-search",
            query="https://www.capterra.com/project-management-software/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
