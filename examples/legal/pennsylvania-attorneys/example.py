"""Pennsylvania Attorneys API example.

Search every attorney registered in Pennsylvania by attorney ID, name, employer, city, county,
ZIP or status. Returns admission date, registration status, employer, address, phone,
disciplinary district and whether public discipline exists. Refreshed weekly from the
Disciplinary Board's attorney register.

API page: https://dataguru.cc/apis/pennsylvania-attorneys/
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
            "pennsylvania-attorneys",
            city="Philadelphia",
            page_size=5,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
