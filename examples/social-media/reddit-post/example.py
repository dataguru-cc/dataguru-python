"""Reddit Post API example.

Scrape Reddit posts, subreddits, user profiles and listing pages with metrics, flairs, and
metadata.

API page: https://dataguru.cc/apis/reddit-post/
Price:    $0.0054 per successful request ($5.40 per 1,000)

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
            "reddit-post",
            url="https://www.reddit.com/r/webdev/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
