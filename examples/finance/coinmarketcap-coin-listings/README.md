# CoinMarketCap Coin Listings API: Python example

Get CoinMarketCap's ranked cryptocurrency list with each coin's price, market cap, 24h volume, supply and 1h/24h/7d/30d/1y price changes in your chosen currency.

A working Python example for the DataGuru **CoinMarketCap Coin Listings API**, a CoinMarketCap scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/coinmarketcap-coin-listings/
- Documentation: https://dataguru.cc/documentation/coinmarketcap-coin-listings/
- Endpoint: `POST https://api.dataguru.cc/api/v1/coinmarketcap/coins/listings`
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
| `currency` | string | no | Fiat currency code to quote prices in, e.g. USD, EUR, GBP (default USD). |
| `limit` | integer | no | Number of coins to return, starting from the top (1-500). Default: `100`. |
| `sort` | string | no | Rank coins by this field, highest first. Default: `market_cap`. |

## Response

Top-level fields: `currency`, `sort`, `total_coins`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "currency": "USD",
  "sort": "market_cap",
  "total_coins": 7685,
  "returned_results": 100,
  "results": [
    {
      "rank": 1,
      "id": 1,
      "name": "Bitcoin",
      "symbol": "BTC",
      "slug": "bitcoin",
      "url": "https://coinmarketcap.com/currencies/bitcoin/",
      "logo": "https://s2.coinmarketcap.com/static/img/coins/64x64/1.png",
      "currency": "USD",
      "price": 45899.29007045168,
      "market_cap": 923490273770.7325,
      "fully_diluted_market_cap": 963885091479.49,
      "volume_24h": 32152925352.97789,
      "market_cap_dominance": 55.049,
      "percent_change_1h": 1.020872021016,
      "percent_change_24h": -1.806853928173,
      "percent_change_7d": -3.507630498389,
      "percent_change_30d": -29.934840269329,
      "percent_change_1y": -48.807824778529,
      "circulating_supply": 20119925.0,
      "total_supply": 20119925.0,
      "max_supply": 21000000.0,
      "market_pair_count": 12815,
      "date_added": "2010-07-13T00:00:00.000Z",
      "last_updated": "2026-12-15T13:04:57.031Z",
      "tags": [
        "mineable",
        "pow",
        "sha-256",
        "store-of-value",
        "state-channel"
      ]
    },
    {
      "rank": 10,
      "id": 1437,
      "name": "Zcash",
      "symbol": "ZEC",
      "slug": "zcash",
      "url": "https://coinmarketcap.com/currencies/zcash/",
      "logo": "https://s2.coinmarketcap.com/static/img/coins/64x64/1437.png",
      "currency": "USD",
      "price": 632.6174366307818,
      "market_cap": 10763398575.980124,
      "fully_diluted_market_cap": 13284966169.25,
      "volume_24h": 826236819.7495775,
      "market_cap_dominance": 0.6416,
      "percent_change_1h": 0.748963917843,
      "percent_change_24h": -10.262492296547,
      "percent_change_7d": -16.357267513556,
      "percent_change_30d": -31.232476888071,
      "percent_change_1y": 54.083425028148,
      "circulating_supply": 17014071.93785907,
      "total_supply": 17014071.93785907,
      "max_supply": 21000000.0,
      "market_pair_count": 711,
      "date_added": "2016-10-29T00:00:00.000Z",
      "last_updated": "2026-12-15T13:04:57.133Z",
      "tags": [
        "mineable",
        "pow",
        "equihash",
        "medium-of-exchange",
        "privacy"
      ]
    },
    {
      "rank": 14,
      "id": 1975,
      "name": "Chainlink",
      "symbol": "LINK",
      "slug": "chainlink",
      "url": "https://coinmarketcap.com/currencies/chainlink/",
      "logo": "https://s2.coinmarketcap.com/static/img/coins/64x64/1975.png",
      "currency": "USD",
      "price": 6.981049096729554,
      "market_cap": 5353417293.361721,
      "fully_diluted_market_cap": 6981049096.73,
      "volume_24h": 242712264.24334064,
      "market_cap_dominance": 0.3191,
      "percent_change_1h": 0.938685880677,
      "percent_change_24h": -2.80059943487,
      "percent_change_7d": -6.941204532039,
      "percent_change_30d": -25.136602714094,
      "percent_change_1y": -48.929127507183,
      "circulating_supply": 766849970.424884,
      "total_supply": 1000000000.0,
      "max_supply": 1000000000.0,
      "market_pair_count": 2326,
      "date_added": "2017-09-20T00:00:00.000Z",
      "last_updated": "2026-12-15T13:04:57.066Z",
      "tags": [
        "platform",
        "cosmos-ecosystem",
        "defi",
        "privacy",
        "interoperability"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "CoinMarketCap Coin Listings",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/coinmarketcap/coins/listings" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## Related APIs

- [Investing.com Market Search](../../finance/investing-market-search/) (https://dataguru.cc/apis/investing-market-search/)
- [Investing.com Stock Details](../../finance/investing-stock-details/) (https://dataguru.cc/apis/investing-stock-details/)
- [SEC EDGAR Company Search](../../finance/secedgar-company-search/) (https://dataguru.cc/apis/secedgar-company-search/)
- [SEC EDGAR Company Filings](../../finance/secedgar-company-filings/) (https://dataguru.cc/apis/secedgar-company-filings/)
- [CoinMarketCap Coin Details](../../finance/coinmarketcap-coin-details/) (https://dataguru.cc/apis/coinmarketcap-coin-details/)
- [CoinGecko Coin Listings](../../finance/coingecko-coin-listings/) (https://dataguru.cc/apis/coingecko-coin-listings/)
