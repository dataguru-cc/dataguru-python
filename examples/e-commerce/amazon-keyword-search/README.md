# Amazon Keyword Search API: Python example

Search Amazon by keyword and get matching products with titles, prices, ratings and review counts.

A working Python example for the DataGuru **Amazon Keyword Search API**, a Amazon scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/amazon-keyword-search/
- Documentation: https://dataguru.cc/documentation/amazon-keyword-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/amazon/keyword-search`
- Price: $0.0008 per successful request ($0.80 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of products to return (1-50). Default: `10`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, GB, DE). Default: `US`. |
| `query` | string | yes | Search keywords, e.g. "wireless mouse". |

## Response

Top-level fields: `query`, `total_results_parsed`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "wireless mouse",
  "total_results_parsed": 10,
  "results": [
    {
      "asin": "B07CMS5Q6P",
      "title": "Logitech G305 Lightspeed Wireless Gaming Mouse, Hero 12K Sensor - Black",
      "url": "https://www.amazon.com/Logitech-LIGHTSPEED-Wireless-Gaming-Mouse/dp/B07CMS5Q6P/ref=sr_1_1?dib=eyJ2IjoiMSJ9.FNm_Mwa6UD-Hx_ZSsD4FBuntwpFksuSZV0f5mBlqfofs074R3y3-tuvNQyDwAyg6l6-df1JxpPrENP4u2CKOR5UJ7Cc2_iM7C42V9hK-5RNJgToErCT6e-cEHTLXgYlJUWvJluA5XgYRa-ThX_YqJpaUkis-FdrkxRXxKUNFrLbwgRBE5_OXAC191ha-qR6EkEuJG5Vb83b9iGuEIZqnaI_aJ4fK2pZVki4W_r8vW50.pfZUgatbgtARTEMzhwrAmG6sFYsTQmM_ETqSEAAVcd0&dib_tag=se&keywords=wireless+mouse&qid=1797341205&sr=8-1",
      "image": "https://m.media-amazon.com/images/I/51sg9BLSMTL._AC_UY218_.jpg",
      "price": "$26.99",
      "rating": "4.6",
      "reviews_count": "41.1K"
    },
    {
      "asin": "B004YAVF8I",
      "title": "Logitech M185 Compact Ambidextrous 2.4 GHz Wireless Mouse - Swift Grey",
      "url": "https://www.amazon.com/Logitech-Wireless-Mouse-M185-Swift/dp/B004YAVF8I/ref=sr_1_2?dib=eyJ2IjoiMSJ9.FNm_Mwa6UD-Hx_ZSsD4FBuntwpFksuSZV0f5mBlqfofs074R3y3-tuvNQyDwAyg6l6-df1JxpPrENP4u2CKOR5UJ7Cc2_iM7C42V9hK-5RNJgToErCT6e-cEHTLXgYlJUWvJluA5XgYRa-ThX_YqJpaUkis-FdrkxRXxKUNFrLbwgRBE5_OXAC191ha-qR6EkEuJG5Vb83b9iGuEIZqnaI_aJ4fK2pZVki4W_r8vW50.pfZUgatbgtARTEMzhwrAmG6sFYsTQmM_ETqSEAAVcd0&dib_tag=se&keywords=wireless+mouse&qid=1797341205&sr=8-2",
      "image": "https://m.media-amazon.com/images/I/51WN5aXZWIL._AC_UY218_.jpg",
      "price": "$12.99",
      "rating": "4.5",
      "reviews_count": "46.3K"
    },
    {
      "asin": "B015NBTAOW",
      "title": "TECKNET Wireless Mouse, 2.4G Ergonomic Computer Mouse, 2600 DPI, Purple",
      "url": "https://www.amazon.com/TeckNet-Ergonomic-Wireless-Chromebook-Adjustment/dp/B015NBTAOW/ref=sr_1_3?dib=eyJ2IjoiMSJ9.FNm_Mwa6UD-Hx_ZSsD4FBuntwpFksuSZV0f5mBlqfofs074R3y3-tuvNQyDwAyg6l6-df1JxpPrENP4u2CKOR5UJ7Cc2_iM7C42V9hK-5RNJgToErCT6e-cEHTLXgYlJUWvJluA5XgYRa-ThX_YqJpaUkis-FdrkxRXxKUNFrLbwgRBE5_OXAC191ha-qR6EkEuJG5Vb83b9iGuEIZqnaI_aJ4fK2pZVki4W_r8vW50.pfZUgatbgtARTEMzhwrAmG6sFYsTQmM_ETqSEAAVcd0&dib_tag=se&keywords=wireless+mouse&qid=1797341205&sr=8-3",
      "image": "https://m.media-amazon.com/images/I/71tqvuHgIlL._AC_UY218_.jpg",
      "price": "$9.98",
      "rating": "4.5",
      "reviews_count": "80.3K"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Amazon Keyword Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/amazon/keyword-search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "wireless mouse"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
- [eBay Search](../../e-commerce/ebay-search/) (https://dataguru.cc/apis/ebay-search/)
