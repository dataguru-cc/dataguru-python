"""Instagram Profile API example.

Get a public Instagram profile: name, bio, link, follower and following counts and more.

API page: https://dataguru.cc/apis/instagram-profile/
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
            "instagram-profile",
            profile_url="https://www.instagram.com/nasa/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
