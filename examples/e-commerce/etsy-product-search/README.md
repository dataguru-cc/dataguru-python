# Etsy Product Search API: Python example

Search Etsy by keyword and get matching listings with titles, prices and discounts, shop names and ratings, badges, free-shipping flags and images.

A working Python example for the DataGuru **Etsy Product Search API**, a Etsy scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/etsy-product-search/
- Documentation: https://dataguru.cc/documentation/etsy-product-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/etsy/products/search`
- Price: $0.0031 per successful request ($3.10 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of search results to return (up to 12, the first page of results). Default: `12`. |
| `location` | string | no | Two-letter country code (default US). Prices are shown in that country's currency. |
| `query` | string | yes | Search keywords, e.g. "leather duffle bag" |

## Response

Top-level fields: `query`, `location`, `returned_results`, `results`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "query": "leather duffle bag",
  "location": "US",
  "returned_results": 12,
  "results": [
    {
      "listing_id": "4480876782",
      "title": "Personalized Gift for Him Leather Duffle Bag & Toiletry Bag and Luggage Tag Set",
      "url": "https://www.etsy.com/listing/4480876782/personalized-gift-for-him-leather-duffle",
      "price": {
        "current_price": 140,
        "original_price": 350,
        "discount_percent": 60,
        "currency": "USD",
        "currency_symbol": "$"
      },
      "shop_rating": 4.7,
      "shop_review_count": 5700,
      "shop_name": "IlgarLeather",
      "shop_id": "32655831",
      "image": "https://i.etsystatic.com/32655831/r/il/edc0ca/7911819871/il_255x319.7911819871_p66v.jpg",
      "badges": [
        "Popular now"
      ],
      "free_shipping": true,
      "sponsored": true
    },
    {
      "listing_id": "841622531",
      "title": "Personalized Mens Travel Bag, Full Grain Leather Duffel Bag, Monogrammed Duffle Bag, Weekend Luggage Bag,Unique Christmas Gifts,Carry-on Bag",
      "url": "https://www.etsy.com/listing/841622531/personalized-mens-travel-bag-full-grain",
      "price": {
        "current_price": 158.9,
        "original_price": 317.8,
        "discount_percent": 50,
        "currency": "USD",
        "currency_symbol": "$"
      },
      "shop_rating": 4.8,
      "shop_review_count": 2100,
      "shop_name": "EchoLeatherShop",
      "shop_id": "18172200",
      "image": "https://i.etsystatic.com/18172200/r/il/277704/2421917398/il_255x319.2421917398_dlhq.jpg",
      "badges": [
        "Bestseller"
      ],
      "free_shipping": true,
      "sponsored": true
    },
    {
      "listing_id": "1059332803",
      "title": "Leather Duffle Bag, Large Travel Bag, Mens Leather Weekend Bag, Personalized Outdoor Bag, Holdall Bag, Groomsmen Gift Bag",
      "url": "https://www.etsy.com/listing/1059332803/leather-duffle-bag-large-travel-bag-mens",
      "price": {
        "current_price": 80,
        "original_price": 200,
        "discount_percent": 60,
        "currency": "USD",
        "currency_symbol": "$"
      },
      "shop_rating": 4.8,
      "shop_review_count": 18500,
      "shop_name": "CKRLeather",
      "shop_id": "19785539",
      "image": "https://i.etsystatic.com/19785539/r/il/75dc4b/3214461818/il_255x319.3214461818_c2jk.jpg",
      "badges": [
        "Etsy’s Pick"
      ],
      "free_shipping": true,
      "sponsored": true
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Etsy Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/etsy/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "leather duffle bag"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
