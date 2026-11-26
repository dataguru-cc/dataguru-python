"""TikTok Post API example.

Get details of a public TikTok post/video: caption, creator, video download links, music, views,
likes, shares and bookmarks.

API page: https://dataguru.cc/apis/tiktok-post/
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
            "tiktok-post",
            post_url="https://www.tiktok.com/@khaby.lame/video/7681719358225239326",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
