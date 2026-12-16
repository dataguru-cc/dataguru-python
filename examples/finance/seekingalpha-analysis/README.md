# Seeking Alpha Technical & Fundamental Analysis API: Python example

Scrape technical indicator summaries, author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels from Seeking Alpha.

A working Python example for the DataGuru **Seeking Alpha Technical & Fundamental Analysis API**, a Seeking Alpha scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/seekingalpha-analysis/
- Documentation: https://dataguru.cc/documentation/seekingalpha-analysis/
- Endpoint: `POST https://api.dataguru.cc/api/v1/seekingalpha/analysis`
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
| `target` | string | yes | Ticker symbol or Seeking Alpha quote/analysis URL, e.g. AAPL |

## Response

Top-level fields: `technical_indicator_summaries`, `author_opinions`, `bull_vs_bear_arguments`, `earnings_call_transcripts`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "technical_and_fundamental_analysis": {
    "technical_indicator_summaries": {
      "rsi": "Neutral",
      "macd": "Buy",
      "moving_averages": "Buy"
    },
    "author_opinions": [
      {
        "author": "Tangerine Tan Capital",
        "stance": "Bullish",
        "summary": "Apple: Rented AI, Hidden Costs, And A Premium Valuation (Rating Downgrade)"
      },
      {
        "author": "Delta Analyst",
        "stance": "Bullish",
        "summary": "Apple: The $599 Million Test For Preserving Services Margins"
      }
    ],
    "bull_vs_bear_arguments": {
      "bull": [],
      "bear": []
    },
    "earnings_call_transcripts": []
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Seeking Alpha Technical & Fundamental Analysis",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/seekingalpha/analysis" \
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
