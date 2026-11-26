"""Upwork Freelancer Search API example.

Search Upwork freelancers by skill or keyword and get matching talent with names, titles, hourly
rates, Job Success Scores, badges, earnings, locations, skills and profile links.

API page: https://dataguru.cc/apis/upwork-freelancer-search/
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
            "upwork-freelancer-search",
            query="react developer",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
