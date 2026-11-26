"""Justia Lawyer Search API example.

Search Justia's US lawyer directory by state, city and practice area and get up to 40 lawyers
per page with firms, phone numbers, addresses, ratings, experience, practice areas and law
schools.

API page: https://dataguru.cc/apis/justia-lawyer-search/
Price:    $0.0012 per successful request ($1.20 per 1,000)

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
            "justia-lawyer-search",
            state="CA",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
