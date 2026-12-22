# WIPO Law Details API: Python example

Extract full IP legislation, treaty, or judicial decision metadata and PDF links from WIPO Lex.

A working Python example for the DataGuru **WIPO Law Details API**, a WIPO scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/wipo-law-details/
- Documentation: https://dataguru.cc/documentation/wipo-law-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/law-details`
- Price: $0.0015 per successful request ($1.50 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `record_type` | string | no | Record type when passing a bare ID (legislation, treaty, judgment, or auto) Default: `auto`. |
| `target` | string | yes | WIPO Lex record ID or full detail URL (e.g. 11262, https://www.wipo.int/wipolex/en/legislation/details/11262) |

## Response

Top-level fields: `id`, `record_type`, `title`, `jurisdiction`, `summary`, `metadata`, `documents`, `url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "11262",
  "record_type": "legislation",
  "title": "Law on the Protection of Patent Rights, Afghanistan",
  "jurisdiction": "Afghanistan",
  "summary": null,
  "metadata": {
    "Year of Version": "1967",
    "Dates": {
      "Adopted": "June 10, 1967"
    },
    "Type of Text": "Main IP Laws",
    "Subject Matter": "Patents (Inventions)",
    "Pashto": "د مخترع او مكتشف د حقوقو د ملاتړ قانون",
    "WIPO Lex No.": "AF015"
  },
  "documents": [
    {
      "label": "د مخترع او مكتشف د حقوقو د ملاتړ قانون",
      "url": "https://wipolex-res.wipo.int/edocs/lexdocs/laws/ps/af/af015ps.pdf?last-modified=1383304506&Expires=1797945733&Signature=aPjrkG8zXx0c2JmSdxL-f0CAg-m4arJAXmEbDju3y4u3MEEHIQT46UUYj1nSFtjOUtkOj38OoH0Wll8NROfG3SZhFrGVFrmVfkPbQMH814mGedyP3vJfSm3PuRKQIhFviv1hc9vUDr5iEOKwsDjGTOQ3fL3oyTTyV7f1pxlvTyKq5JZQxB6Y3ILvQ8pJ66NiV8QcG2BLgFf~3gioj9ZwMacHLHoDYLoFl48J~psNPbGJhix6kNMpyyei0f7rM0pGg7RNWR5jhqX52RFKmsTHFsFNNT4okUfbvBilB5itLBF~cbj5oCneL0evHE39fbgFngEIzk1QYLosEQUgbTgelA__&Key-Pair-Id=K1QGBX7Y6FHYJN"
    }
  ],
  "url": "https://www.wipo.int/wipolex/en/legislation/details/11262",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "WIPO Law Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wipo/law-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "https://www.wipo.int/wipolex/en/legislation/details/11262"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
