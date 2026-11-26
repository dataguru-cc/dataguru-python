"""OpenCorporates Company Details API example.

Get a company's OpenCorporates record, including number, status, type, jurisdiction, registered
address, agent, industry codes, previous names, controlling and parent companies, subsidiaries,
branches, control statements, trademarks, gazette notices and similarly named companies.

API page: https://dataguru.cc/apis/opencorporates-company-details/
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
            "opencorporates-company-details",
            company_url="https://opencorporates.com/companies/gb/00002065",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
