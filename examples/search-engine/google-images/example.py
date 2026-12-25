"""Google Images API example.

Search Google Images by keyword or image URL and extract image results, thumbnails, sources, and
dimensions.

API page: https://dataguru.cc/apis/google-images/
Price:    $0.0021 per successful request ($2.10 per 1,000)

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
            "google-images",
            url="https://www.google.com/search?q=golden+retriever&udm=2",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
