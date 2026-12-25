# TradingView Trading Strategies API: Python example

Scrape community trading strategies from TradingView including title, author, badge, description, publish date, boosts, and preview image.

A working Python example for the DataGuru **TradingView Trading Strategies API**, a TradingView scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/tradingview-trading-strategies/
- Documentation: https://dataguru.cc/documentation/tradingview-trading-strategies/
- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/strategies`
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
| `url` | string | no | TradingView strategies directory or specific strategy URL Default: `https://www.tradingview.com/scripts/strategies/`. |

## Response

Top-level fields: `title`, `author`, `badge`, `summary`, `url`, `publication_date`, `boosts`, `comments_count`, `preview_image`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "trading_strategies": [
    {
      "title": "FVGStructure",
      "author": "PyneSys",
      "badge": "Library",
      "summary": "FVGStructure This library holds the building blocks of fair value gap entry models: the three-candle gap, swing points, breaks of structure and changes of character, the order block before a move, and the extreme of a range of bars. We wrote it for our research scripts, and you can import it into yours. How it works 1. Gaps. Three candles leave a fair value gap when the wicks of the first and the…",
      "url": "https://www.tradingview.com/script/NTy4fO0s-FVGStructure/",
      "publication_date": "2026-12-05T12:14:58.000Z",
      "boosts": 3,
      "comments_count": 0,
      "preview_image": "https://s3.tradingview.com/n/NTy4fO0s_mid.png?v=1796482235"
    },
    {
      "title": "VirtualPortfolio",
      "author": "fly_coolbot",
      "badge": "Library",
      "summary": "VirtualPortfolio lets a Pine script hold and trade several symbols at once : a stock/bond/gold mix, a sector rotation, or a risk-parity portfolio. TradingView's built-in strategy engine trades only the chart's symbol, so multi-asset ideas usually cannot be backtested properly. This library keeps a virtual portfolio for you, with cash, positions, commissions, and the performance statistics you'd…",
      "url": "https://www.tradingview.com/script/uhEQqq3i/",
      "publication_date": "2026-11-30T04:01:43.000Z",
      "boosts": 0,
      "comments_count": 0,
      "preview_image": "https://s3.tradingview.com/u/uhEQqq3i_mid.png?v=1796040241"
    },
    {
      "title": "YearlyPerformanceTable",
      "author": "Ku_Hero",
      "badge": "Library",
      "summary": "Yearly Performance Table (library) This library is for strategy authors. It reads the closed trades of your strategy and draws a table with one row per calendar year: Year | Net profit | Max drawdown | Trades | Profit factor | Win rate plus an \"All\" row for the whole history, labelled with the first and last year that has closed trades, e.g. \"All (2012-2026)\". An optional second table shows net…",
      "url": "https://www.tradingview.com/script/gRtG6oS4-YearlyPerformanceTable/",
      "publication_date": "2026-11-13T10:11:28.000Z",
      "boosts": 2,
      "comments_count": 0,
      "preview_image": "https://s3.tradingview.com/g/gRtG6oS4_mid.png?v=1794567116"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "TradingView Trading Strategies",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/tradingview/strategies" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Listings](../../finance/coinmarketcap-coin-listings/) (https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
