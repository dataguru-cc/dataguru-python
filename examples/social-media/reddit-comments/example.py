"""Reddit Comments API example.

Scrape complete nested comment trees and replies from a Reddit post or discussion thread.

API page: https://dataguru.cc/apis/reddit-comments/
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
            "reddit-comments",
            url="https://www.reddit.com/r/webdev/comments/1xz4eyx/does_anyone_else_look_back_so_fondly_on_the_days/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
