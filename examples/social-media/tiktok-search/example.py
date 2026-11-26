"""TikTok Search API example.

Search TikTok for videos by keyword or hashtag with metrics, music details, and media URLs.

API page: https://dataguru.cc/apis/tiktok-search/
Price:    $0.0009 per successful request ($0.90 per 1,000)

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
            "tiktok-search",
            query="cooking",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
