"""Glassdoor Company Reviews API example.

Get a company's Glassdoor employee ratings from its Glassdoor URL, including overall and
category ratings, rating distributions, CEO approval, review counts, company profile and
featured employee reviews with pros and cons.

API page: https://dataguru.cc/apis/glassdoor-company-reviews/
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
            "glassdoor-company-reviews",
            company_url="https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
