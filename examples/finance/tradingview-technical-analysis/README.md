# TradingView Technical & Fundamental Analysis API: Python example

Scrape technical indicator summaries (RSI, MACD, Moving Averages), author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels.

A working Python example for the DataGuru **TradingView Technical & Fundamental Analysis API**, a TradingView scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tradingview-technical-analysis/
- Documentation: https://dataguru.cc/documentation/tradingview-technical-analysis/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/analysis`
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
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or TradingView/analysis URL (e.g. NASDAQ-AAPL) |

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
        "author": "AnabelSignals",
        "stance": "Bullish",
        "summary": "My dear subscribers, My technical analysis for APPLE is below: The price is coiling around a solid key level - 338.45 Bias - Bullish Technical Indicators: Pivot Points High anticipates a potential price reversal. Super trend shows a clear buy, giving a perfect indicators' convergence. Goal - 3"
      },
      {
        "author": "Sarav_",
        "stance": "Bearish",
        "summary": "AAPL is approaching a critical decision zone within its broader ascending channel. While the primary trend remains bullish, the internal daily structure and weakening RSI suggest increasing downside pressure. 🔶 FIBONACCI & MARKET STRUCTURE Measuring the November bullish impulse from $325.06 to $36"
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
    "endpoint": "TradingView Technical & Fundamental Analysis",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tradingview/analysis" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "NASDAQ-AAPL"}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
