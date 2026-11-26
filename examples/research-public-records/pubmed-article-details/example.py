"""PubMed Article Details API example.

Get a PubMed article's full record, including abstract sections, authors with affiliations and
ORCID iDs, journal details, MeSH terms, keywords, chemicals, grants, references, citing
articles, DOI and free full-text links.

API page: https://dataguru.cc/apis/pubmed-article-details/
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
            "pubmed-article-details",
            article_url="https://pubmed.ncbi.nlm.nih.gov/31452104/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
