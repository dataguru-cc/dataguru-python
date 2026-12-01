"""LinkedIn Profile API example.

Scrape a public LinkedIn profile for identity, about text, experience, education and published
articles.

API page: https://dataguru.cc/apis/linkedin-profile/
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
        # Replace the example value with a real one before running.
        data = dg.call(
            "linkedin-profile",
            profile_url="https://www.linkedin.com/in/<profile>",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
