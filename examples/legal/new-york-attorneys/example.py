"""New York Attorneys API example.

Search every attorney registered in New York State by registration number, name, firm location,
county, law school or registration status. Returns firm, full address, phone, year admitted,
judicial department, law school and current registration status. Refreshed weekly from the
official NYS Attorney Registration database.

API page: https://dataguru.cc/apis/new-york-attorneys/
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
            "new-york-attorneys",
            last_name="Smith",
            city="Brooklyn",
            page_size=5,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
