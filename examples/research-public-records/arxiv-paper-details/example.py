"""arXiv Paper Details API example.

Get an arXiv paper's full record, including abstract, authors, subjects, submission and revision
dates, version history, comments, journal reference, DOI, license and PDF, HTML and source
links.

API page: https://dataguru.cc/apis/arxiv-paper-details/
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
            "arxiv-paper-details",
            paper_url="https://arxiv.org/abs/1706.03762",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
