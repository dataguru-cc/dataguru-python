"""USPTO Patent Details API example.

Extract full patent metadata, abstract, claims, description, classifications, and prior art
citations from USPTO PPUBS.

API page: https://dataguru.cc/apis/uspto-patent-details/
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
            "uspto-patent-details",
            target="US-11000000-B2",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
