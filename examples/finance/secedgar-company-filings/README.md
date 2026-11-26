# SEC EDGAR Company Filings API: Python example

Get a company's SEC EDGAR profile and filings, including industry, state of incorporation, fiscal year end, addresses and former names, plus each filing's form type, dates, description and document links.

A working Python example for the DataGuru **SEC EDGAR Company Filings API**, a SEC EDGAR scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/secedgar-company-filings/
- Documentation: https://dataguru.cc/documentation/secedgar-company-filings/
- Endpoint: `POST https://api.dataguru.cc/api/v1/secedgar/companies/filings`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
  "cik": "string",
  "name": "string",
  "url": "https://example.com/...",
  "entity_type": "string",
  "tickers": [
    "string"
  ],
  "exchanges": [
    "string"
  ],
  "sic": "string",
  "sic_description": "string",
  "filer_category": "string",
  "ein": "string",
  "state_of_incorporation": "string",
  "fiscal_year_end": "string",
  "phone": "string",
  "website": "string",
  "business_address": {
    "street1": "string",
    "street2": "string",
    "city": "string",
    "state_or_country": "string",
    "zip_code": "string"
  },
  "mailing_address": {
    "street1": "string",
    "street2": "string",
    "city": "string",
    "state_or_country": "string",
    "zip_code": "string"
  },
  "former_names": [
    {
      "name": "string",
      "from": "string",
      "to": "string"
    }
  ],
  "form_types": [
    "string"
  ],
  "total_filings": 0,
  "returned_filings": 0,
  "filings": [
    {
      "accession_number": "string",
      "form": "string",
      "filing_date": "2026-01-01T12:00:00Z",
      "report_date": "2026-01-01T12:00:00Z",
      "acceptance_datetime": "string",
      "description": "string",
      "items": [
        "string"
      ],
      "file_number": "string",
      "size_bytes": 0,
      "is_xbrl": false,
      "primary_document": "string",
      "document_url": "https://example.com/...",
      "filing_index_url": "https://example.com/..."
    }
  ],
  "error": "string",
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
