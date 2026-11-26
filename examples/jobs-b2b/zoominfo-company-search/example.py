"""ZoomInfo Company Search API example.

Search ZoomInfo by company name or keyword and get the top matching companies with their
ZoomInfo IDs, profile URLs, websites, logos and headquarters, plus the top matching people with
job titles and employers.

API page: https://dataguru.cc/apis/zoominfo-company-search/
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
            "zoominfo-company-search",
            query="stripe",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
