"""X (Twitter) Profile API example.

Get a public X (Twitter) profile: name, handle, bio, followers, following, verified status, and
profile picture.

API page: https://dataguru.cc/apis/x-profile/
Price:    $0.0025 per successful request ($2.50 per 1,000)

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
            "x-profile",
            profile_url="https://x.com/NASA",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
