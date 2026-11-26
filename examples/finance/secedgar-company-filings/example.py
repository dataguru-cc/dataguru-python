"""SEC EDGAR Company Filings API example.

Get a company's SEC EDGAR profile and filings, including industry, state of incorporation,
fiscal year end, addresses and former names, plus each filing's form type, dates, description
and document links.

API page: https://dataguru.cc/apis/secedgar-company-filings/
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
            "secedgar-company-filings",
            cik="320193",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
