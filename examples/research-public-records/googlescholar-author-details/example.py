"""Google Scholar Author Details API example.

Get a researcher's Google Scholar profile, including affiliation, verified email domain,
homepage, research interests, citation count, h-index and i10-index, citations per year, co-
authors and publications with citation counts.

API page: https://dataguru.cc/apis/googlescholar-author-details/
Price:    $0.0053 per successful request ($5.30 per 1,000)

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
            "googlescholar-author-details",
            author_url="https://scholar.google.com/citations?user=JicYPdAAAAAJ",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
