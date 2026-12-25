# SEC EDGAR Company Filings API: Python example

Get a company's SEC EDGAR profile and filings, including industry, state of incorporation, fiscal year end, addresses and former names, plus each filing's form type, dates, description and document links.

A working Python example for the DataGuru **SEC EDGAR Company Filings API**, a SEC EDGAR scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/secedgar-company-filings/
- Documentation: https://dataguru.cc/documentation/secedgar-company-filings/
- Endpoint: `POST https://api.dataguru.cc/api/v1/secedgar/companies/filings`
- Price: $0.0006 per successful request ($0.60 per 1,000). New accounts get $1.00 of free credit.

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
| `cik` | string | yes | CIK number (e.g. 320193), stock ticker (e.g. AAPL) or EDGAR company URL (e.g. https://www.sec.gov/edgar/browse/?CIK=320193). |
| `form_type` | string | no | Only return these form types, comma separated (e.g. "10-K,10-Q,8-K"). Leave empty for all forms. |
| `limit` | integer | no | Maximum number of filings to return (1-200). Default: `20`. |

## Response

Top-level fields: `cik`, `name`, `url`, `entity_type`, `tickers`, `exchanges`, `sic`, `sic_description`, `filer_category`, `ein`, `state_of_incorporation`, `fiscal_year_end`, `phone`, `website`, `business_address`, `mailing_address`, `former_names`, `form_types`, `total_filings`, `returned_filings`, `filings`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "cik": "0000320193",
  "name": "Apple Inc.",
  "url": "https://www.sec.gov/edgar/browse/?CIK=320193",
  "entity_type": "operating",
  "tickers": [
    "AAPL"
  ],
  "exchanges": [
    "Nasdaq"
  ],
  "sic": "3571",
  "sic_description": "Electronic Computers",
  "filer_category": "Large accelerated filer",
  "ein": "942404110",
  "state_of_incorporation": "CA",
  "fiscal_year_end": "09-25",
  "phone": "+1 555-0100",
  "website": "",
  "business_address": {
    "street1": "ONE APPLE PARK WAY",
    "street2": "",
    "city": "CUPERTINO",
    "state_or_country": "CA",
    "zip_code": "95014"
  },
  "mailing_address": {
    "street1": "ONE APPLE PARK WAY",
    "street2": "",
    "city": "CUPERTINO",
    "state_or_country": "CA",
    "zip_code": "95014"
  },
  "former_names": [
    {
      "name": "APPLE INC",
      "from": "2007-01-10",
      "to": "2019-08-05"
    },
    {
      "name": "APPLE COMPUTER INC",
      "from": "1994-01-26",
      "to": "2007-01-04"
    },
    {
      "name": "APPLE COMPUTER INC/ FA",
      "from": "1997-07-28",
      "to": "1997-07-28"
    }
  ],
  "form_types": [],
  "total_filings": 2289,
  "returned_filings": 20,
  "filings": [
    {
      "accession_number": "0001140361-26-042798",
      "form": "8-K",
      "filing_date": "2026-11-09",
      "report_date": "2026-11-05",
      "acceptance_datetime": "2026-11-09T21:30:40.000Z",
      "description": "",
      "items": [
        "8.01",
        "9.01"
      ],
      "file_number": "001-36743",
      "size_bytes": 1029343,
      "is_xbrl": true,
      "primary_document": "ef20085077_8k.htm",
      "document_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126042798/ef20085077_8k.htm",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000114036126042798/0001140361-26-042798-index.htm"
    },
    {
      "accession_number": "0000320193-26-000026",
      "form": "10-K",
      "filing_date": "2026-11-03",
      "report_date": "2026-09-26",
      "acceptance_datetime": "2026-11-03T13:05:15.000Z",
      "description": "10-K",
      "items": [],
      "file_number": "001-36743",
      "size_bytes": 10902198,
      "is_xbrl": true,
      "primary_document": "aapl-20260926.htm",
      "document_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/0000320193-26-000026-index.htm"
    },
    {
      "accession_number": "0000320193-26-000024",
      "form": "8-K",
      "filing_date": "2026-11-02",
      "report_date": "2026-11-02",
      "acceptance_datetime": "2026-11-02T21:30:23.000Z",
      "description": "8-K",
      "items": [
        "2.02",
        "9.01"
      ],
      "file_number": "001-36743",
      "size_bytes": 420455,
      "is_xbrl": true,
      "primary_document": "aapl-20261102.htm",
      "document_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000024/aapl-20261102.htm",
      "filing_index_url": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000024/0000320193-26-000024-index.htm"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "SEC EDGAR Company Filings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/secedgar/companies/filings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cik": "320193"}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
- [CoinGecko Coin Listings](../../finance/coingecko-coin-listings/) (https://dataguru.cc/apis/coingecko-coin-listings/)
