"""Crunchbase Organization Details API example.

Get a company's Crunchbase profile from its Crunchbase organization URL, including description,
website, headquarters, industries, employee range, rank, founders, key people, funding rounds,
investors, investments, acquisitions, similar companies, news and contact links.

API page: https://dataguru.cc/apis/crunchbase-organization-details/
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
            "crunchbase-organization-details",
            organization_url="https://www.crunchbase.com/organization/stripe",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
