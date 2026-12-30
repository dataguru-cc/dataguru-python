"""Taobao Category Directory API example.

Get the public Taobao category directory from the overseas homepage, with category ids, names,
and catalogue URLs.

API page: https://dataguru.cc/apis/taobao-category-directory/
Price:    $0.0005 per successful request ($0.50 per 1,000)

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
            "taobao-category-directory",
            location="SG",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
