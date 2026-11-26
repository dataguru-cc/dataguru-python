"""Google Patents Patent Search API example.

Search Google Patents by keyword and get matching patents and applications with publication
numbers, titles, snippets, inventors, assignees, priority, filing, grant and publication dates,
PDF and drawing links, family status by country and the top assignees, inventors and CPC
classes.

API page: https://dataguru.cc/apis/googlepatents-patent-search/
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
            "googlepatents-patent-search",
            query="noise cancellation headphones",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
