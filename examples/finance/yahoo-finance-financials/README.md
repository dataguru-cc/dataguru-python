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
    "period": "FY2023",
    "income_statement": {
      "revenue": 383285000000,
      "operating_income": 114301000000,
      "net_income": 96995000000
    },
    "balance_sheet": {
      "cash": 61560000000,
      "total_debt": 111090000000,
      "total_assets": 352580000000
    },
    "cash_flow_statement": {
      "operating_cash_flow": 110540000000,
      "capital_expenditures": 10960000000,
      "free_cash_flow": 106160000000
    }
  },
  "available_periods": [
    "TTM",
    "FY2026",
    "FY2025",
    "FY2024",
    "FY2023"
  ],
  "all_periods": {
    "income_statement": {
      "total_revenue": {
        "TTM": 478834000000,
        "FY2026": 478834000000,
        "FY2025": 416161000000,
        "FY2024": 391035000000,
        "FY2023": 383285000000
      },
      "cost_of_revenue": {
        "TTM": -245232000000,
        "FY2026": -245232000000,
        "FY2025": -220960000000,
        "FY2024": -210352000000,
        "FY2023": -214137000000
      },
      "gross_profit": {
        "TTM": 233602000000,
        "FY2026": 233602000000,
        "FY2025": 195201000000,
        "FY2024": 180683000000,
        "FY2023": 169148000000
      },
      "selling_general_and_administrative_expenses": {
        "TTM": -29774000000,
        "FY2026": -29774000000,
        "FY2025": -27601000000,
        "FY2024": -26097000000,
        "FY2023": -24932000000
      },
      "research_and_development_expenses": {
        "TTM": -45765000000,
        "FY2026": -45765000000,
        "FY2025": -34550000000,
        "FY2024": -31370000000,
        "FY2023": -29915000000
      },
      "operating_income_expenses": {
        "TTM": -75539000000,
        "FY2026": -75539000000,
        "FY2025": -62151000000,
        "FY2024": -57467000000,
        "FY2023": -54847000000
      },
      "total_operating_profit_loss": {
        "TTM": 158063000000,
        "FY2026": 158063000000,
        "FY2025": 133050000000,
        "FY2024": 123216000000,
        "FY2023": 114301000000
      },
      "total_net_finance_income_expense": {
        "TTM": null,
        "FY2026": null,
        "FY2025": null,
        "FY2024": null,
        "FY2023": -183000000
      },
      "other_income_expense_non_operating": {
        "TTM": 1174000000,
        "FY2026": 1174000000,
        "FY2025": -321000000,
        "FY2024": 269000000,
        "FY2023": -565000000
      },
      "non_operating_income_expenses_total": {
        "TTM": 1174000000,
        "FY2026": 1174000000,
        "FY2025": -321000000,
        "FY2024": 269000000,
        "FY2023": -565000000
      },
      "pretax_income": {
        "TTM": 159237000000,
        "FY2026": 159237000000,
        "FY2025": 132729000000,
        "FY2024": 123485000000,
        "FY2023": 113736000000
      },
      "provision_for_income_tax": {
        "TTM": -27062000000,
        "FY2026": -27062000000,
        "FY2025": -20719000000,
        "FY2024": -29749000000,
        "FY2023": -16741000000
      },
      "net_income_from_continuing_operations": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "net_income_after_extraordinary_items_and_discontinued_operations": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "net_income_after_non_controlling_minority_interests": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "net_income_available_to_common_stockholders": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "diluted_net_income_available_to_common_stockholders": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "total_gross_dividends": {
        "TTM": 15704000000,
        "FY2026": 15704000000,
        "FY2025": 15413000000,
        "FY2024": 15218000000,
        "FY2023": null
      },
      "common_dividend_per_share": {
        "TTM": 1060.0,
        "FY2026": 1060.0,
        "FY2025": 1020.0,
        "FY2024": 980.0,
        "FY2023": 940.0
      },
      "basic_eps": {
        "TTM": 9010.0,
        "FY2026": 9010.0,
        "FY2025": 7490.0,
        "FY2024": 6110.0,
        "FY2023": 6160.0
      },
      "diluted_eps": {
        "TTM": 8980.0,
        "FY2026": 8980.0,
        "FY2025": 7460.0,
        "FY2024": 6080.0,
        "FY2023": 6130.0
      },
      "basic_weighted_average_shares_outstanding": {
        "TTM": 14661935000,
        "FY2026": 14661935000,
        "FY2025": 14948500000,
        "FY2024": 15343783000,
        "FY2023": 15744231000
      },
      "diluted_weighted_average_shares_outstanding": {
        "TTM": 14720306000,
        "FY2026": 14720306000,
        "FY2025": 15004697000,
        "FY2024": 15408095000,
        "FY2023": 15812547000
      },
      "reported_normalized_diluted_eps": {
        "TTM": null,
        "FY2026": null,
        "FY2025": null,
        "FY2024": 6750.0,
        "FY2023": null
      },
      "ebit": {
        "TTM": 159237000000,
        "FY2026": 159237000000,
        "FY2025": 132729000000,
        "FY2024": 123485000000,
        "FY2023": 113736000000
      },
      "ebitda": {
        "TTM": 172660000000,
        "FY2026": 172660000000,
        "FY2025": 144427000000,
        "FY2024": 134930000000,
        "FY2023": 125255000000
      },
      "normalized_ebitda": {
        "TTM": 186449000000,
        "FY2026": 186449000000,
        "FY2025": 157290000000,
        "FY2024": 146618000000,
        "FY2023": 136088000000
      },
      "normalized_income": {
        "TTM": 143619870000,
        "FY2026": 143619870000,
        "FY2025": 122866372000,
        "FY2024": 103982000000,
        "FY2023": 106235549000
      },
      "total_unusual_items": {
        "TTM": 13789000000,
        "FY2026": 13789000000,
        "FY2025": 12863000000,
        "FY2024": 11688000000,
        "FY2023": 10833000000
      }
    },
    "balance_sheet": {
      "total_assets": {
        "FY2023": 352580000000,
        "FY2024": 364980000000,
        "FY2025": 359240000000,
        "FY2026": 404550000000
      },
      "total_current_assets": {
        "FY2023": 143570000000,
        "FY2024": 152990000000,
        "FY2025": 147960000000,
        "FY2026": 173860000000
      },
      "cash_cash_equivalents_short_term_investments": {
        "FY2023": 61560000000,
        "FY2024": 65170000000,
        "FY2025": 54700000000,
        "FY2026": 56720000000
      },
      "inventories": {
        "FY2023": 6330000000,
        "FY2024": 7290000000,
        "FY2025": 5720000000,
        "FY2026": 14540000000
      },
      "trade_and_other_receivables_current": {
        "FY2023": 60990000000,
        "FY2024": 66240000000,
        "FY2025": 72960000000,
        "FY2026": 83710000000
      },
      "other_current_assets": {
        "FY2023": 14700000000,
        "FY2024": 14290000000,
        "FY2025": 14590000000,
        "FY2026": 18880000000
      },
      "total_non_current_assets": {
        "FY2023": 209020000000,
        "FY2024": 211990000000,
        "FY2025": 211280000000,
        "FY2026": 230690000000
      },
      "total_liabilities": {
        "FY2023": 290440000000,
        "FY2024": 308030000000,
        "FY2025": 285510000000,
        "FY2026": 292460000000
      },
      "total_equity": {
        "FY2023": 62150000000,
        "FY2024": 56950000000,
        "FY2025": 73730000000,
        "FY2026": 112090000000
      },
      "debt_maturity_schedule_total": {
        "FY2023": 111090000000,
        "FY2024": 106630000000,
        "FY2025": 98660000000,
        "FY2026": 80110000000
      },
      "capital_lease_obligation_maturity_schedule_total": {
        "FY2023": 1020000000,
        "FY2024": 896000000,
        "FY2025": 1230000000,
        "FY2026": 1460000000
      },
      "operating_lease_obligation_maturity_schedule_total": {
        "FY2023": 11820000000,
        "FY2024": 11530000000,
        "FY2025": 12490000000,
        "FY2026": 12910000000
      },
      "total_debt": {
        "FY2023": 111090000000,
        "FY2024": 106630000000,
        "FY2025": 98660000000,
        "FY2026": 80110000000
      },
      "net_debt": {
        "FY2023": 49530000000,
        "FY2024": 41460000000,
        "FY2025": 43960000000,
        "FY2026": 23390000000
      },
      "working_capital": {
        "FY2023": -1740000000,
        "FY2024": -23410000000,
        "FY2025": -17670000000,
        "FY2026": 3940000000
      },
      "invested_capital": {
        "FY2023": 173230000000,
        "FY2024": 163580000000,
        "FY2025": 172390000000,
        "FY2026": 192200000000
      },
      "tangible_book_value": {
        "FY2023": 62150000000,
        "FY2024": 56950000000,
        "FY2025": 62640000000,
        "FY2026": 91820000000
      },
      "common_equity_book_value": {
        "FY2023": 62150000000,
        "FY2024": 56950000000,
        "FY2025": 73730000000,
        "FY2026": 112090000000
      }
    },
    "cash_flow_statement": {
      "cash_flow_from_operating_activities_indirect": {
        "FY2023": 110540000000,
        "FY2024": 118250000000,
        "FY2025": 111480000000,
        "FY2026": 145100000000,
        "TTM": 145100000000
      },
      "cash_flow_from_investing_activities": {
        "FY2023": 3710000000,
        "FY2024": 2940000000,
        "FY2025": 15200000000,
        "FY2026": -17280000000,
        "TTM": -17280000000
      },
      "cash_flow_from_financing_activities": {
        "FY2023": -108490000000,
        "FY2024": -121980000000,
        "FY2025": -120690000000,
        "FY2026": -127450000000,
        "TTM": -127450000000
      },
      "cash_and_cash_equivalents_end_of_period": {
        "FY2023": 30740000000,
        "FY2024": 29940000000,
        "FY2025": 35930000000,
        "FY2026": 36310000000,
        "TTM": 36310000000
      },
      "free_cash_flow_to_firm": {
        "FY2023": 106160000000,
        "FY2024": 105160000000,
        "FY2025": 123770000000,
        "FY2026": 150910000000,
        "TTM": 150910000000
      },
      "capital_expenditure_calculated": {
        "FY2023": 10960000000,
        "FY2024": 9450000000,
        "FY2025": 12720000000,
        "FY2026": 9040000000,
        "TTM": 9040000000
      },
      "issuance_of_capital_stock": {
        "FY2023": 0,
        "FY2024": 0,
        "FY2025": 0,
        "FY2026": 0,
        "TTM": 0
      },
      "repurchase_of_capital_stock": {
        "FY2023": -77550000000,
        "FY2024": -94950000000,
        "FY2025": -90710000000,
        "FY2026": -86390000000,
        "TTM": -86390000000
      },
      "free_cash_flow_to_cash_flow_from_operating_activities": {
        "FY2023": 0.91,
        "FY2024": 0.92,
        "FY2025": 0.91,
        "FY2026": 0.94,
        "TTM": 0.94
      }
    }
  },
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
