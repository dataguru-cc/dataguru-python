"""GitHub Developer Talent Sourcing & Profiles API example.

Scrape GitHub developer profile information for technical recruiting and talent sourcing,
including contact links, company, location, followers, and pinned repositories with stars.

API page: https://dataguru.cc/apis/github-talent-sourcing/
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
        # Replace the example value with a real one before running.
        data = dg.call(
            "github-talent-sourcing",
            target="<github-username>",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
