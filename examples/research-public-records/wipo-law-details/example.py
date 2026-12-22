"""WIPO Law Details API example.

Extract full IP legislation, treaty, or judicial decision metadata and PDF links from WIPO Lex.

API page: https://dataguru.cc/apis/wipo-law-details/
Price:    $0.0015 per successful request ($1.50 per 1,000)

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
            "wipo-law-details",
            target="https://www.wipo.int/wipolex/en/legislation/details/11262",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
