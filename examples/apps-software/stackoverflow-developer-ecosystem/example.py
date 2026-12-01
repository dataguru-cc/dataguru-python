"""Stack Overflow & GitHub Developer Ecosystem API example.

Scrape developer ecosystem data combining GitHub repository metrics and Stack Overflow technical
Q&A with accepted answers and code blocks.

API page: https://dataguru.cc/apis/stackoverflow-developer-ecosystem/
Price:    $0.0055 per successful request ($5.50 per 1,000)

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
            "stackoverflow-developer-ecosystem",
            target="huggingface/transformers",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
