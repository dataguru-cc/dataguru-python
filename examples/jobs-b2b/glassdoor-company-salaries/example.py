"""Glassdoor Company Salaries API example.

Get a company's Glassdoor salary report from its Glassdoor URL, with base and total pay
percentiles for its most-reported job titles, salary counts and company profile.

API page: https://dataguru.cc/apis/glassdoor-company-salaries/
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
            "glassdoor-company-salaries",
            company_url="https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
