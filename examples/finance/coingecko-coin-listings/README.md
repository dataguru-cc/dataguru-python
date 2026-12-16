# CoinGecko Coin Listings API: Python example

Get CoinGecko's ranked cryptocurrency list, optionally for one category, with each coin's price, market cap, 24h volume, supply, all-time high and low and 1h/24h/7d/30d/1y price changes in your chosen currency.

A working Python example for the DataGuru **CoinGecko Coin Listings API**, a CoinGecko scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/coingecko-coin-listings/
- Documentation: https://dataguru.cc/documentation/coingecko-coin-listings/
- Endpoint: `POST https://api.dataguru.cc/api/v1/coingecko/coins/listings`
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
| `category` | string | no | Optional CoinGecko category id to list only that category, e.g. layer-1, decentralized-finance-defi, meme-token. |
| `currency` | string | no | Currency code to quote prices in, e.g. USD, EUR, GBP, BTC (default USD). |
| `limit` | integer | no | Number of coins to return, starting from the top (1-500). Default: `100`. |
| `sort` | string | no | Rank coins by this field, highest first. Default: `market_cap`. |

## Response

Top-level fields: `currency`, `sort`, `category`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "currency": "USD",
  "sort": "market_cap",
  "category": null,
  "returned_results": 100,
  "results": [
    {
      "rank": 46,
      "id": "quant-network",
      "name": "Quant",
      "symbol": "QNT",
      "url": "https://www.coingecko.com/en/coins/quant-network",
      "image": "https://coin-images.coingecko.com/coins/images/3370/large/5ZOu7brX_400x400.jpg?1696504070",
      "currency": "USD",
      "price": 116.43,
      "market_cap": 1694359363.0,
      "fully_diluted_valuation": 1700914488.0,
      "volume_24h": 40455286.0,
      "high_24h": 117.51,
      "low_24h": 109.77,
      "price_change_24h": 0.581359,
      "percent_change_1h": 2.4967,
      "percent_change_24h": 0.43039,
      "percent_change_7d": -4.1472,
      "percent_change_30d": -23.3318,
      "percent_change_1y": 51.6389,
      "market_cap_change_24h": 0.47703,
      "circulating_supply": 14556178.164081175,
      "total_supply": 14612493.0,
      "max_supply": 14612493.0,
      "all_time_high": 427.42,
      "all_time_high_change": -72.75994,
      "all_time_high_date": "2021-09-11T01:15:00.000Z",
      "all_time_low": 0.215773,
      "all_time_low_change": 53859.45193,
      "all_time_low_date": "2018-08-22T16:00:00.000Z",
      "roi_percent": 4634.675572693042,
      "last_updated": "2026-12-15T13:03:57.000Z"
    },
    {
      "rank": 67,
      "id": "algorand",
      "name": "Algorand",
      "symbol": "ALGO",
      "url": "https://www.coingecko.com/en/coins/algorand",
      "image": "https://coin-images.coingecko.com/coins/images/4380/large/download.png?1696504978",
      "currency": "USD",
      "price": 0.09968,
      "market_cap": 906012750.0,
      "fully_diluted_valuation": 906016107.0,
      "volume_24h": 101511950.0,
      "high_24h": 0.100633,
      "low_24h": 0.089781,
      "price_change_24h": 0.00521967,
      "percent_change_1h": 3.0739,
      "percent_change_24h": 5.39248,
      "percent_change_7d": -7.1458,
      "percent_change_30d": 24.9411,
      "percent_change_1y": -16.7597,
      "market_cap_change_24h": 5.54608,
      "circulating_supply": 9087626878.499338,
      "total_supply": 9087660544.37587,
      "max_supply": 10000000000.0,
      "all_time_high": 3.56,
      "all_time_high_change": -97.2009,
      "all_time_high_date": "2019-06-20T06:51:19.000Z",
      "all_time_low": 0.069639,
      "all_time_low_change": 43.13952,
      "all_time_low_date": "2026-11-21T06:17:20.000Z",
      "roi_percent": -94.7793723383408,
      "last_updated": "2026-12-15T13:03:57.000Z"
    },
    {
      "rank": 74,
      "id": "ethereum-classic",
      "name": "Ethereum Classic",
      "symbol": "ETC",
      "url": "https://www.coingecko.com/en/coins/ethereum-classic",
      "image": "https://coin-images.coingecko.com/coins/images/453/large/ethereum-classic-logo.png?1696501717",
      "currency": "USD",
      "price": 4.58,
      "market_cap": 730424026.0,
      "fully_diluted_valuation": 730424026.0,
      "volume_24h": 23571133.0,
      "high_24h": 4.81,
      "low_24h": 4.49,
      "price_change_24h": -0.22122450013130202,
      "percent_change_1h": 1.3849,
      "percent_change_24h": -4.60452,
      "percent_change_7d": -4.7161,
      "percent_change_30d": -23.6176,
      "percent_change_1y": -64.9976,
      "market_cap_change_24h": -4.57572,
      "circulating_supply": 159335320.44587147,
      "total_supply": 159335320.44587147,
      "max_supply": 210700000.0,
      "all_time_high": 167.09,
      "all_time_high_change": -97.25702,
      "all_time_high_date": "2021-05-06T10:34:22.000Z",
      "all_time_low": 0.615038,
      "all_time_low_change": 645.17641,
      "all_time_low_date": "2016-07-24T16:00:00.000Z",
      "roi_percent": 1917.071163095054,
      "last_updated": "2026-12-15T13:03:57.000Z"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinGecko Coin Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coingecko/coins/listings" \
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
