"""PACER Docket Search API example.

Search US federal court filings from PACER records in the free RECAP archive by keyword, court,
case name, docket number, party or filing date and get up to 20 of the newest matching documents
with case names, courts, filing dates, text excerpts and docket links.

API page: https://dataguru.cc/apis/pacer-docket-search/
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
            "pacer-docket-search",
            query="motion to dismiss",
            limit=5,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
