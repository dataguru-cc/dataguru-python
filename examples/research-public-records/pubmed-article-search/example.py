"""PubMed Article Search API example.

Search PubMed by keyword and get matching biomedical articles with titles, authors, journal,
publication date, abstract, keywords, publication types, DOI and free full-text links.

API page: https://dataguru.cc/apis/pubmed-article-search/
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
            "pubmed-article-search",
            query="crispr gene therapy",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
