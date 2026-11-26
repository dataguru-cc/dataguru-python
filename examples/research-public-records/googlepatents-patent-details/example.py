"""Google Patents Patent Details API example.

Get a patent's full record from its Google Patents URL or publication number, including
abstract, claims, description, inventors, assignees, key dates, legal status and expiration, CPC
classifications, citations, cited-by, similar documents, legal events, family and drawings.

API page: https://dataguru.cc/apis/googlepatents-patent-details/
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
            "googlepatents-patent-details",
            patent_url="https://patents.google.com/patent/US5812678A/en",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
