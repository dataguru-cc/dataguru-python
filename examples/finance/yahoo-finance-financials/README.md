# Yahoo Finance Financial Statements API: Python example

Scrape income statement, balance sheet, and cash flow statement metrics from Yahoo Finance.

A working Python example for the DataGuru **Yahoo Finance Financial Statements API**, a Yahoo Finance scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/yahoo-finance-financials/
- Documentation: https://dataguru.cc/documentation/yahoo-finance-financials/
- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/financials`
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
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `period` | string | no | Optional fiscal period (e.g. FY2025, TTM); defaults to latest annual period |
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL |

## Response

Top-level fields: `financial_statements`, `available_periods`, `all_periods`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "financial_statements": {
    "period": "string",
    "income_statement": {
      "revenue": 0,
      "operating_income": 0,
      "net_income": 0
    },
    "balance_sheet": {
      "cash": 0,
      "total_debt": 0,
      "total_assets": 0
    },
    "cash_flow_statement": {
      "operating_cash_flow": 0,
      "capital_expenditures": 0,
      "free_cash_flow": 0
    }
  },
  "available_periods": [
    "string"
  ],
  "all_periods": {
    "income_statement": {},
    "balance_sheet": {},
    "cash_flow_statement": {}
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yahoo Finance Financial Statements",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yahoo-finance/financials" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "AAPL"}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
