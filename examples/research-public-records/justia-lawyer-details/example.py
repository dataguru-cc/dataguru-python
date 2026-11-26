"""Justia Lawyer Details API example.

Get a lawyer's Justia profile, including firm, offices, phone, website, ratings, practice areas,
bar admissions, education, experience, awards, associations, languages and fees.

API page: https://dataguru.cc/apis/justia-lawyer-details/
Price:    $0.0022 per successful request ($2.20 per 1,000)
          This example also runs justia-lawyer-search first to find a URL, billed separately.

Run:
    pip install dataguru-sdk
    export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
    python example.py
"""
import json
import re
import sys

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        sys.exit("No matching URL in the search results. Try another search.")
    return match.group(0)


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        # 1. Find a URL with Justia Lawyer Search.
        search = dg.call(
            "justia-lawyer-search",
            state="CA",
        )
        url = first_url(search, r"https://lawyers\.justia\.com/lawyer/[\w%./?=&~-]+")

        # 2. Get the full details for it.
        data = dg.call(
            "justia-lawyer-details",
            profile_url=url,
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
