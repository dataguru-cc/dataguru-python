"""Monster Job Search API example.

Search Monster.com job listings by keyword and location and get matching jobs with titles,
companies, locations, salaries, employment types, posting dates, summaries and apply links.

API page: https://dataguru.cc/apis/monster-job-search/
Price:    $0.0018 per successful request ($1.80 per 1,000)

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
            "monster-job-search",
            query="product manager",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
