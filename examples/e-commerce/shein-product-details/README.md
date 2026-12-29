# SHEIN Product Details API: Python example

Get SHEIN product details including price, brand, images, variants, specifications, ratings, and breadcrumbs from a product URL or goods id.

A working Python example for the DataGuru **SHEIN Product Details API**, a SHEIN scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/shein-product-details/
- Documentation: https://dataguru.cc/documentation/shein-product-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/shein/products/details`
- Price: $0.0047 per successful request ($4.70 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [SHEIN Product Search](../../e-commerce/shein-product-search/) to find a `product_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code used for geolocation (default US). |
| `product_url` | string | yes | Full SHEIN product URL or numeric goods id (e.g. https://us.shein.com/Avenya-Halter-Neck-Tie-Back-Sexy-Ruffle-Mini-Dress-Party-Dress-Wedding-Guest-Outfit-Night-Out-Event-Birthday-Party-p-559080414.html). |

## Response

Top-level fields: `product_id`, `product_group_id`, `sku`, `title`, `url`, `brand`, `price`, `currency`, `availability`, `description`, `color`, `colors`, `size`, `material`, `style`, `rating`, `review_count`, `main_image`, `images`, `breadcrumbs`, `specifications`, `variants`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "title": "Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic",
  "description": "Free Returns ✓ Free Shipping✓. Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic- Women Beachwear at SHEIN.",
  "url": "https://us.shein.com/Women-s-Sexy-Casual-Cute-Sparkly-Cowl-Deep-V-Neck-Knit-Backless-Sweater-Dress-Beach-Cover-Up-Vacation-Summer-Aesthetic-p-453953109.html",
  "product_group_id": "z2604181511562771",
  "brand": "SHEIN",
  "images": [
    "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_900x.webp",
    "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/87/1778831474eb5764b9ec99b7d126a597dcb9df8bf6_thumbnail_900x.webp",
    "https://img.ltwebstatic.com/v4/j/spmp/2026/12/10/c6/1796872184588e164ec0998843bb5231598b9f09b9_thumbnail_900x.webp",
    "https://img.ltwebstatic.com/v4/j/spmp/2026/08/01/c5/17855976045fb4ab16637509e399b5ad423bd8b949_thumbnail_900x.webp",
    "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/09/17788314703430260565e7c3eff540011c90181a62_thumbnail_900x.webp"
  ],
  "main_image": "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_900x.webp",
  "colors": [
    "Gold"
  ],
  "variants": [
    {
      "sku": "I0mo40b3hmku56",
      "title": "Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic - Size M",
      "size": "M",
      "price": 38.01,
      "currency": "USD",
      "availability": "InStock",
      "url": "https://us.shein.com/Women-s-Sexy-Casual-Cute-Sparkly-Cowl-Deep-V-Neck-Knit-Backless-Sweater-Dress-Beach-Cover-Up-Vacation-Summer-Aesthetic-p-453953109.html?contentIds=&goods_id=453953109&pageType=topBanner&skucode=I0mo40b3hmku56",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_405x552.jpg"
    },
    {
      "sku": "I0mo40b3h8hjkv",
      "title": "Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic - Size S",
      "size": "S",
      "price": 38.01,
      "currency": "USD",
      "availability": "InStock",
      "url": "https://us.shein.com/Women-s-Sexy-Casual-Cute-Sparkly-Cowl-Deep-V-Neck-Knit-Backless-Sweater-Dress-Beach-Cover-Up-Vacation-Summer-Aesthetic-p-453953109.html?contentIds=&goods_id=453953109&pageType=topBanner&skucode=I0mo40b3h8hjkv",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_405x552.jpg"
    },
    {
      "sku": "I7mo40b3ic1jxm",
      "title": "Women's Sexy Casual Cute Sparkly Cowl Deep V Neck Knit Backless Sweater Dress Beach Cover Up Vacation Summer, Aesthetic - Size L",
      "size": "L",
      "price": 38.01,
      "currency": "USD",
      "availability": "InStock",
      "url": "https://us.shein.com/Women-s-Sexy-Casual-Cute-Sparkly-Cowl-Deep-V-Neck-Knit-Backless-Sweater-Dress-Beach-Cover-Up-Vacation-Summer-Aesthetic-p-453953109.html?contentIds=&goods_id=453953109&pageType=topBanner&skucode=I7mo40b3ic1jxm",
      "image": "https://img.ltwebstatic.com/v4/j/spmp/2026/05/15/5d/1778831468a32fe70cee52dc1de11eae0682c39571_thumbnail_405x552.jpg"
    }
  ],
  "price": 38.01,
  "currency": "USD",
  "availability": "InStock",
  "breadcrumbs": [
    {
      "name": "Women Clothing",
      "url": "https://us.shein.com/Women Clothing-c-2030.html"
    },
    {
      "name": "Women Beachwear",
      "url": "https://us.shein.com/Women Beachwear-c-2039.html"
    },
    {
      "name": "Women Cover Ups",
      "url": "https://us.shein.com/Women Cover Ups-c-2176.html"
    }
  ],
  "sku": "sz260418151156277135297",
  "color": "Gold",
  "size": "XS",
  "material": "100% Polyester, Knitwear",
  "style": "Plain",
  "rating": 4.7,
  "review_count": 1,
  "specifications": [
    {
      "name": "color",
      "value": "Gold"
    },
    {
      "name": "material",
      "value": "Knitwear"
    },
    {
      "name": "composition",
      "value": "100% Polyester"
    }
  ],
  "product_id": "453953109",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "SHEIN Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/shein/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
