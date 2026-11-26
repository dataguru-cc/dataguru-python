"""Companies House Company Details API example.

Get a UK company's Companies House record, including status, type, registered office,
incorporation date, accounts and confirmation statement dates, SIC codes, previous names,
officers, persons with significant control and recent filing history.

API page: https://dataguru.cc/apis/companieshouse-company-details/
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
            "companieshouse-company-details",
            company_url="https://find-and-update.company-information.service.gov.uk/company/00002065",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
