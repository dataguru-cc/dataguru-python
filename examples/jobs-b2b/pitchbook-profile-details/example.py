"""PitchBook Profile Details API example.

Get a company, investor or fund profile from its PitchBook profile URL, including description,
quick facts, website, headquarters, industries and verticals, funding rounds, investors,
investments and acquisitions, exits, competitors, subsidiaries, patents, related news and FAQs.

API page: https://dataguru.cc/apis/pitchbook-profile-details/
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
            "pitchbook-profile-details",
            profile_url="https://pitchbook.com/profiles/company/54782-29",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
