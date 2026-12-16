# SEC EDGAR Company Search API: Python example

Search SEC EDGAR by company name, person name or ticker and get matching filers with their CIK number, tickers, exchanges, state and EDGAR page links.

A working Python example for the DataGuru **SEC EDGAR Company Search API**, a SEC EDGAR scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/secedgar-company-search/
- Documentation: https://dataguru.cc/documentation/secedgar-company-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/secedgar/companies/search`
- Price: $0.0012 per successful request ($1.20 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `query` | string | yes | Company name, person name or ticker, e.g. "apple" or "TSLA". |

## Response

Top-level fields: `query`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "apple",
  "total_results": 231,
  "returned_results": 20,
  "results": [
    {
      "cik": "0000320193",
      "name": "Apple Inc.",
      "tickers": [
        "AAPL"
      ],
      "exchanges": [
        "Nasdaq"
      ],
      "state": "",
      "url": "https://www.sec.gov/edgar/browse/?CIK=320193",
      "filings_url": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000320193&owner=include"
    },
    {
      "cik": "0001418121",
      "name": "Apple Hospitality REIT, Inc.",
      "tickers": [
        "APLE"
      ],
      "exchanges": [
        "NYSE"
      ],
      "state": "",
      "url": "https://www.sec.gov/edgar/browse/?CIK=1418121",
      "filings_url": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001418121&owner=include"
    },
    {
      "cik": "0000903042",
      "name": "APPLEBAUM EUGENE",
      "tickers": [],
      "exchanges": [],
      "state": "MI",
      "url": "https://www.sec.gov/edgar/browse/?CIK=903042",
      "filings_url": "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000903042&owner=include"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "SEC EDGAR Company Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/secedgar/companies/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "apple"}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
- [CoinGecko Coin Listings](../../finance/coingecko-coin-listings/) (https://dataguru.cc/apis/coingecko-coin-listings/)
