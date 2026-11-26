"""Instagram Post API example.

Get the details of a public Instagram post or reel: caption, hashtags, tagged users, media and
engagement.

API page: https://dataguru.cc/apis/instagram-post/
Price:    $0.0008 per successful request ($0.80 per 1,000)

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
            "instagram-post",
            post_url="https://www.instagram.com/p/Dfc1mYxFevS/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
