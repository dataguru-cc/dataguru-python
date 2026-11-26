"""PACER Docket Details API example.

Get a US federal court docket from PACER records in the free RECAP archive, with case name,
docket number, court and the 30 most recent docket entries, their filing dates, docket text and
document links.

API page: https://dataguru.cc/apis/pacer-docket-details/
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
            "pacer-docket-details",
            docket_url="https://www.courtlistener.com/docket/4214664/national-veterans-legal-services-program-v-united-states/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
