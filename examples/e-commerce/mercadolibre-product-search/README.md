# Mercado Libre Product Search API: Python example

Search Mercado Libre by keyword in a Latin American country and get matching listings with titles, prices in local currency, discounts, installments, ratings, sellers, shipping and images.

A working Python example for the DataGuru **Mercado Libre Product Search API**, a Mercado Libre scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/mercadolibre-product-search/
- Documentation: https://dataguru.cc/documentation/mercadolibre-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/mercadolibre/products/search`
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
| `limit` | integer | no | Maximum number of search results to return (up to 50). Default: `24`. |
| `location` | string | no | Two-letter code of the Mercado Libre country site to search (default AR). One of AR, MX, BR, CO, CL, PE, UY, EC. |
| `query` | string | yes | Search keywords, e.g. "iphone" |

## Response

Top-level fields: `query`, `country`, `site`, `total_results`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "iphone",
  "country": "AR",
  "site": "mercadolibre.com.ar",
  "total_results": 4833,
  "returned_results": 24,
  "results": [
    {
      "item_id": "MLA1544823835",
      "product_id": "MLA1055308917",
      "title": "Apple iPhone 17 (256 GB) - Negro - Distribuidor Autorizado",
      "url": "https://www.mercadolibre.com.ar/apple-iphone-17-256-gb-negro-distribuidor-autorizado/p/MLA1055308917",
      "price": {
        "current_price": 2599999,
        "original_price": 2999999,
        "discount_percent": 13,
        "currency": "ARS",
        "installments": "Mismo precio 6 cuotas de ARS 433,333"
      },
      "rating": 4.9,
      "seller": "Apple",
      "official_store": true,
      "image": "https://http2.mlstatic.com/D_NQ_NP_908347-MLA104127137314_012026-O.webp",
      "shipping": "Mañana | Gratis",
      "promotions": [],
      "sold_quantity": 1000,
      "category_id": "MLA1055",
      "sponsored": false
    },
    {
      "item_id": "MLA1544340915",
      "product_id": "MLA1027172667",
      "title": "Apple iPhone 15 (128 GB) - Azul - Distribuidor Autorizado",
      "url": "https://www.mercadolibre.com.ar/apple-iphone-15-128-gb-azul-distribuidor-autorizado/p/MLA1027172667",
      "price": {
        "current_price": 1849999,
        "original_price": 2289999,
        "discount_percent": 19,
        "currency": "ARS",
        "installments": "Mismo precio 12 cuotas de ARS 154,166"
      },
      "rating": 4.9,
      "seller": "Apple",
      "official_store": true,
      "image": "https://http2.mlstatic.com/D_NQ_NP_901991-MLA96144091409_102025-O.webp",
      "shipping": "Mañana | Gratis",
      "promotions": [],
      "sold_quantity": 100,
      "category_id": "MLA1055",
      "sponsored": false
    },
    {
      "item_id": "MLA2395078216",
      "product_id": "MLA1040287792",
      "title": "Apple iPhone 16 (128 GB) - Verde azulado - Distribuidor Autorizado",
      "url": "https://www.mercadolibre.com.ar/apple-iphone-16-128-gb-verde-azulado-distribuidor-autorizado/p/MLA1040287792",
      "price": {
        "current_price": 1999999,
        "original_price": 2619999,
        "discount_percent": 23,
        "currency": "ARS",
        "installments": "Mismo precio 12 cuotas de ARS 166,666"
      },
      "rating": 4.9,
      "seller": "Apple",
      "official_store": true,
      "image": "https://http2.mlstatic.com/D_NQ_NP_943980-MLA96153388743_102025-O.webp",
      "shipping": "Mañana | Gratis",
      "promotions": [],
      "sold_quantity": 50,
      "category_id": "MLA1055",
      "sponsored": false
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Mercado Libre Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/mercadolibre/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "iphone"}'
```

## Related APIs

- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
