"""California Attorneys API example.

Search licensed attorneys of the State Bar of California by bar number, name, location, practice
area or law school. Returns license status, admission date, contact details, practice areas,
languages, certified specialties and disciplinary history.

API page: https://dataguru.cc/apis/california-attorneys/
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
            "california-attorneys",
            last_name="Smith",
            city="San Francisco",
            page_size=5,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
