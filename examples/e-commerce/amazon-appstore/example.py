"""Amazon Appstore API example.

Scrape an Amazon Appstore (MAS) app listing for title, price, developer info, permissions,
screenshots and technical details.

API page: https://dataguru.cc/apis/amazon-appstore/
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
            "amazon-appstore",
            product_url="https://www.amazon.com/Netflix-Inc/dp/B005ZXWMUS",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
