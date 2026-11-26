# Finance APIs

Python examples for DataGuru's finance APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## CoinGecko Coin Details API

Get a cryptocurrency's details from its CoinGecko page, including price, rank, market cap, volume, price changes from 1h to 1y, 24h and all-time highs and lows, supply, contract addresses, links, categories and description.

- API page: [https://dataguru.cc/apis/coingecko-coin-details/](https://dataguru.cc/apis/coingecko-coin-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/coingecko/coins/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/coingecko-coin-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/coingecko-coin-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "coingecko-coin-details",
            coin_url="https://www.coingecko.com/en/coins/bitcoin",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `coin_url` | string | yes | Full CoinGecko coin URL (e.g. https://www.coingecko.com/en/coins/bitcoin). |
| `currency` | string | no | Currency code to quote prices in, e.g. USD, EUR, GBP, BTC (default USD). |

## CoinGecko Coin Listings API

Get CoinGecko's ranked cryptocurrency list, optionally for one category, with each coin's price, market cap, 24h volume, supply, all-time high and low and 1h/24h/7d/30d/1y price changes in your chosen currency.

- API page: [https://dataguru.cc/apis/coingecko-coin-listings/](https://dataguru.cc/apis/coingecko-coin-listings/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/coingecko/coins/listings`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/finance/coingecko-coin-listings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/coingecko-coin-listings)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("coingecko-coin-listings")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | no | Optional CoinGecko category id to list only that category, e.g. layer-1, decentralized-finance-defi, meme-token. |
| `currency` | string | no | Currency code to quote prices in, e.g. USD, EUR, GBP, BTC (default USD). |
| `limit` | integer | no | Number of coins to return, starting from the top (1-500). Default: `100`. |
| `sort` | string | no | Rank coins by this field, highest first. Default: `market_cap`. |

## CoinMarketCap Coin Details API

Get a cryptocurrency's details from its CoinMarketCap page, including USD price, rank, market cap, volume, price changes, 24h/52-week/all-time highs and lows, supply, contract addresses, links, tags and description.

- API page: [https://dataguru.cc/apis/coinmarketcap-coin-details/](https://dataguru.cc/apis/coinmarketcap-coin-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/coinmarketcap/coins/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/coinmarketcap-coin-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/coinmarketcap-coin-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "coinmarketcap-coin-details",
            coin_url="https://coinmarketcap.com/currencies/bitcoin/",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `coin_url` | string | yes | Full CoinMarketCap coin URL (e.g. https://coinmarketcap.com/currencies/bitcoin/). |

## CoinMarketCap Coin Listings API

Get CoinMarketCap's ranked cryptocurrency list with each coin's price, market cap, 24h volume, supply and 1h/24h/7d/30d/1y price changes in your chosen currency.

- API page: [https://dataguru.cc/apis/coinmarketcap-coin-listings/](https://dataguru.cc/apis/coinmarketcap-coin-listings/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/coinmarketcap/coins/listings`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/finance/coinmarketcap-coin-listings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/coinmarketcap-coin-listings)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("coinmarketcap-coin-listings")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `currency` | string | no | Fiat currency code to quote prices in, e.g. USD, EUR, GBP (default USD). |
| `limit` | integer | no | Number of coins to return, starting from the top (1-500). Default: `100`. |
| `sort` | string | no | Rank coins by this field, highest first. Default: `market_cap`. |

## Investing.com Market Search API

Search Investing.com by company name or ticker and get matching stocks, ETFs, indices, funds, bonds, currencies, commodities and crypto with their symbol, exchange, country and page URL.

- API page: [https://dataguru.cc/apis/investing-market-search/](https://dataguru.cc/apis/investing-market-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/investing/markets/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/finance/investing-market-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/investing-market-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "investing-market-search",
            query="apple",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `query` | string | yes | Company name, keyword or ticker, e.g. "apple" or "TSLA". |

## Investing.com Stock Details API

Get a stock's quote from its Investing.com page, including price, change, volume, market cap, key ratios, company profile, earnings, analyst consensus, technical summary and dividends.

- API page: [https://dataguru.cc/apis/investing-stock-details/](https://dataguru.cc/apis/investing-stock-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/investing/stocks/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/investing-stock-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/investing-stock-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "investing-stock-details",
            stock_url="https://www.investing.com/equities/apple-computer-inc",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `stock_url` | string | yes | Full Investing.com stock URL (e.g. https://www.investing.com/equities/apple-computer-inc). |

## MarketWatch Equity & ETF Quote API

Scrape equity and ETF quote data from MarketWatch including real-time price, change, bid/ask, ranges, volume, and exchange.

- API page: [https://dataguru.cc/apis/marketwatch-equity-etf/](https://dataguru.cc/apis/marketwatch-equity-etf/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/marketwatch/equity-etf`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/marketwatch-equity-etf](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/marketwatch-equity-etf)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "marketwatch-equity-etf",
            target="AAPL",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or MarketWatch quote URL, e.g. AAPL or SPY |

## SEC EDGAR Company Filings API

Get a company's SEC EDGAR profile and filings, including industry, state of incorporation, fiscal year end, addresses and former names, plus each filing's form type, dates, description and document links.

- API page: [https://dataguru.cc/apis/secedgar-company-filings/](https://dataguru.cc/apis/secedgar-company-filings/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/secedgar/companies/filings`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/secedgar-company-filings](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/secedgar-company-filings)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "secedgar-company-filings",
            cik="320193",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `cik` | string | yes | CIK number (e.g. 320193), stock ticker (e.g. AAPL) or EDGAR company URL (e.g. https://www.sec.gov/edgar/browse/?CIK=320193). |
| `form_type` | string | no | Only return these form types, comma separated (e.g. "10-K,10-Q,8-K"). Leave empty for all forms. |
| `limit` | integer | no | Maximum number of filings to return (1-200). Default: `20`. |

## SEC EDGAR Company Search API

Search SEC EDGAR by company name, person name or ticker and get matching filers with their CIK number, tickers, exchanges, state and EDGAR page links.

- API page: [https://dataguru.cc/apis/secedgar-company-search/](https://dataguru.cc/apis/secedgar-company-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/secedgar/companies/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/finance/secedgar-company-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/secedgar-company-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "secedgar-company-search",
            query="apple",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `query` | string | yes | Company name, person name or ticker, e.g. "apple" or "TSLA". |

## Seeking Alpha Market News API

Scrape breaking market and stock news from Seeking Alpha including headline, tickers, publish timestamp, comments count, and URL.

- API page: [https://dataguru.cc/apis/seekingalpha-market-news/](https://dataguru.cc/apis/seekingalpha-market-news/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/seekingalpha/market-news`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/finance/seekingalpha-market-news](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/seekingalpha-market-news)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("seekingalpha-market-news")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | no | Market news directory, category slug (e.g. top-news, technology, energy, crypto), or news URL Default: `https://seekingalpha.com/market-news`. |

## Seeking Alpha Stock Ideas API

Scrape stock ideas and investment strategies from Seeking Alpha including title, author, ticker, stance, summary, date, and URL.

- API page: [https://dataguru.cc/apis/seekingalpha-stock-ideas/](https://dataguru.cc/apis/seekingalpha-stock-ideas/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/seekingalpha/stock-ideas`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/finance/seekingalpha-stock-ideas](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/seekingalpha-stock-ideas)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("seekingalpha-stock-ideas")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | no | Seeking Alpha stock ideas URL or ticker symbol Default: `https://seekingalpha.com/stock-ideas`. |

## Seeking Alpha Technical & Fundamental Analysis API

Scrape technical indicator summaries, author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels from Seeking Alpha.

- API page: [https://dataguru.cc/apis/seekingalpha-analysis/](https://dataguru.cc/apis/seekingalpha-analysis/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/seekingalpha/analysis`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/seekingalpha-analysis](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/seekingalpha-analysis)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "seekingalpha-analysis",
            target="AAPL",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or Seeking Alpha quote/analysis URL, e.g. AAPL |

## TradingView Custom Indicators API

Scrape community custom indicators from TradingView including title, author, badge, description, publish date, boosts, and preview image.

- API page: [https://dataguru.cc/apis/tradingview-custom-indicators/](https://dataguru.cc/apis/tradingview-custom-indicators/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/indicators`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/finance/tradingview-custom-indicators](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/tradingview-custom-indicators)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("tradingview-custom-indicators")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `url` | string | no | TradingView indicators directory or specific indicator URL Default: `https://www.tradingview.com/scripts/indicators/`. |

## TradingView Technical & Fundamental Analysis API

Scrape technical indicator summaries (RSI, MACD, Moving Averages), author opinions, bull vs. bear arguments, and earnings call transcripts with executive speaker labels.

- API page: [https://dataguru.cc/apis/tradingview-technical-analysis/](https://dataguru.cc/apis/tradingview-technical-analysis/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/analysis`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/tradingview-technical-analysis](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/tradingview-technical-analysis)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "tradingview-technical-analysis",
            target="NASDAQ-AAPL",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or TradingView/analysis URL (e.g. NASDAQ-AAPL) |

## TradingView Trading Strategies API

Scrape community trading strategies from TradingView including title, author, badge, description, publish date, boosts, and preview image.

- API page: [https://dataguru.cc/apis/tradingview-trading-strategies/](https://dataguru.cc/apis/tradingview-trading-strategies/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/tradingview/strategies`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/finance/tradingview-trading-strategies](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/tradingview-trading-strategies)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("tradingview-trading-strategies")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `url` | string | no | TradingView strategies directory or specific strategy URL Default: `https://www.tradingview.com/scripts/strategies/`. |

## Yahoo Finance Equity & ETF Quote API

Scrape equity and ETF quote data from Yahoo Finance including real-time price, change, bid/ask, ranges, volume, and exchange.

- API page: [https://dataguru.cc/apis/yahoo-finance-equity-etf/](https://dataguru.cc/apis/yahoo-finance-equity-etf/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/equity-etf`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/yahoo-finance-equity-etf](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/yahoo-finance-equity-etf)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "yahoo-finance-equity-etf",
            target="AAPL",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL or SPY |

## Yahoo Finance Financial Statements API

Scrape income statement, balance sheet, and cash flow statement metrics from Yahoo Finance.

- API page: [https://dataguru.cc/apis/yahoo-finance-financials/](https://dataguru.cc/apis/yahoo-finance-financials/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/financials`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/yahoo-finance-financials](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/yahoo-finance-financials)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "yahoo-finance-financials",
            target="AAPL",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `period` | string | no | Optional fiscal period (e.g. FY2025, TTM); defaults to latest annual period |
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL |

## Yahoo Finance Valuation & Fundamentals API

Scrape valuation and fundamental metrics from Yahoo Finance including market cap, trailing/forward P/E, EPS, dividend yield, ex-dividend date, target estimate, and beta.

- API page: [https://dataguru.cc/apis/yahoo-finance-valuation/](https://dataguru.cc/apis/yahoo-finance-valuation/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/valuation`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/finance/yahoo-finance-valuation](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/finance/yahoo-finance-valuation)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "yahoo-finance-valuation",
            target="AAPL",
        )
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL |
