"""Texas Attorneys API example.

Search every member of the State Bar of Texas by bar card number, name, firm, city, ZIP,
practice area, law school or status. Returns license date and status, firm, address, phone,
website, practice areas, courts of admittance, law school and public discipline. Refreshed
weekly from the Bar's public directory.

API page: https://dataguru.cc/apis/texas-attorneys/
Price:    $0.001 per record returned ($1.00 per 1,000)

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
            "texas-attorneys",
            city="Houston",
            page_size=5,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
