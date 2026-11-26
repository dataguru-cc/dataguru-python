"""YouTube Video Details API example.

Extract YouTube video details, views, likes, publication date, description, and tags.

API page: https://dataguru.cc/apis/youtube-video/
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
            "youtube-video",
            target="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
