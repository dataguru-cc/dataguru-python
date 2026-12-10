"""Florida Attorneys API example.

Search every member of The Florida Bar by bar number, name, firm, city, ZIP or standing. Returns
firm, full address, office, cell and fax numbers, email, membership status and eligibility to
practise. Refreshed weekly from the Bar's public member directory.

API page: https://dataguru.cc/apis/florida-attorneys/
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
            "florida-attorneys",
            last_name="Garcia",
            city="Miami",
            page_size=5,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
