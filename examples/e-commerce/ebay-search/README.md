# eBay Search API: Python example

Scrape eBay search results including listings, prices, conditions, filters, categories, related searches, and pagination. Accepts a keyword or an eBay search or category browse URL.

A working Python example for the DataGuru **eBay Search API**, a eBay scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/ebay-search/
- Documentation: https://dataguru.cc/documentation/ebay-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/search`
- Price: $0.0026 per successful request ($2.60 per 1,000). New accounts get $1.00 of free credit.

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
| `limit` | integer | no | Maximum number of listings to return (1-60). One eBay results page holds up to 60. Default: `60`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, SG). UK is accepted and mapped to GB. Default: `US`. |
| `query` | string | yes | Search query or full eBay search/browse URL (e.g. 'macbook pro' or 'https://www.ebay.com/b/...'). |

## Response

Top-level fields: `error`, `search_metadata`, `search_information`, `search_results`, `popular_filters`, `categories`, `related_searches`, `inline_results`, `pagination`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_metadata": {
    "status": "Success",
    "ebay_url": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro"
  },
  "search_information": {
    "total_results": 36000,
    "total_results_text": "36,000+ results for macbook pro",
    "query_displayed": null
  },
  "search_results": [
    {
      "position": 23,
      "itemId": "307325343147",
      "title": "Apple MacBook Pro 15\" i7-7920HQ 16GB 512GB SSD Space Gray MPTR2LL/A 84% Health",
      "subtitle": "2017 · 15.4 in",
      "is_new_listing": false,
      "seller": {
        "name": "preownedtech",
        "feedback": "119.4K",
        "extracted_feedback": 119400,
        "positive_feedback_percent": "99.6"
      },
      "condition": "Pre-Owned",
      "is_sponsored": true,
      "rating": "",
      "reviews": "",
      "reviews_link": "",
      "buying_format": "auction",
      "is_best_offer": false,
      "price": "$111.50",
      "extracted_price": 111.5,
      "extracted_price_max": null,
      "original_price": "",
      "extracted_original_price": null,
      "discount": "",
      "link": "https://www.ebay.com/itm/307325343147?_skw=macbook+pro&itmmeta=01M9WWXZQ4129TBNHQK8VV9TM3&hash=item478e0495ab:g:q1AAAeSwdy9rGJML&itmprp=enc%3AAQALAAAA8CHNgUiiE%2FjQhlDTaMiAde%2BJ1JT1%2BP3Yn9o2GU8Onpi4keDipoJ78ibSWsZ747qjCOOx4Nua2TVgkS%2FxeWtrPTOsQmy5lW4cAonuKrc9WK%2B1%2B2yfOvK7wkojVA%2FjMt%2B2Ukm0zeYh4BJsdEjvb9kvtv36ekudsAXGLcJ5cPqRPWkYS2lrTxFOmXp8KRR8ohg14vdhjiTN2I68hRBWOn0qIPtXr2IG0xbS8vCcHhNxGjsyfueUW2D2leDPs9traaWRb6ctSVTSSMMe5ne4bSoiye68zry3qF%2BRiq4RWQjg45eLis4sQNEvV8cVnLuHOq2sPg%3D%3D%7Ctkp%3ABk9SR-r795zPaA",
      "items_sold": "",
      "extracted_items_sold": null,
      "watchers": "",
      "extracted_watchers": null,
      "bids": {
        "count": 51,
        "time_left": "14m left (Today 04:20 PM)"
      },
      "promotion": "",
      "stock_status": "",
      "location": "Located in United States",
      "epid": null,
      "extensions": [
        "preownedtech 99.6% positive (119.4K)"
      ],
      "shipping": "Free delivery",
      "extracted_shipping": 0,
      "delivery_days": "",
      "is_free_return": true,
      "sold_date": null,
      "thumbnail": "https://i.ebayimg.com/images/g/q1AAAeSwdy9rGJML/s-l500.webp",
      "shipping_to": "",
      "product_api_link": "https://api.dataguru.com/ebay/product?api_key=&product_id=307325343147"
    },
    {
      "position": 29,
      "itemId": "336941445350",
      "title": "Apple Macbook Pro 13\" - i5 A1708 8GB 16GB + 256GB 512GB SSD - Ventura - Silver",
      "subtitle": "2017 · 13 in",
      "is_new_listing": false,
      "seller": {
        "name": "meepo-tek",
        "feedback": "14.3K",
        "extracted_feedback": 14300,
        "positive_feedback_percent": "99.7"
      },
      "condition": "Pre-Owned",
      "is_sponsored": true,
      "rating": "",
      "reviews": "",
      "reviews_link": "",
      "buying_format": "Buy It Now",
      "is_best_offer": false,
      "price": "$219.00 to $279.00",
      "extracted_price": 219,
      "extracted_price_max": 279,
      "original_price": "",
      "extracted_original_price": null,
      "discount": "",
      "link": "https://www.ebay.com/itm/336941445350?_skw=macbook+pro&itmmeta=01M9WWXZQ558DNBKZNQ67N7NRE&hash=item4e734670e6:g:0kgAAeSwSwhqaoR8&itmprp=enc%3AAQALAAAAwCHNgUiiE%2FjQhlDTaMiAde%2Bu0UiWOqsTfbqSJmgdSXe6dDQaKkS2ESFFOwG%2FskE06SvZo5oTRKl%2B%2FcWXQ4lT0mtlP3Dl1a9oartS0jZrCFEmwSutcAa440TgwmBzNuNZlAVqUvd%2B%2F1QaWukCS959ilH3XNlLAiVRBnzqpA3e2cYTHK8EPuiTmZe%2BMqOuiKT9NMfm11mu2PXRSLciW3aFbr50xf2QgDjBTGqJuHqePPSAvlgFI59L1HdkhUUU5ZSlow%3D%3D%7Ctkp%3ABlBMUOz795zPaA",
      "items_sold": "",
      "extracted_items_sold": null,
      "watchers": "1+ watchers",
      "extracted_watchers": 1,
      "bids": null,
      "promotion": "Save up to 5% when you buy more",
      "stock_status": "",
      "location": "Located in United States",
      "epid": null,
      "extensions": [
        "meepo-tek 99.7% positive (14.3K)"
      ],
      "shipping": "Free delivery",
      "extracted_shipping": 0,
      "delivery_days": "",
      "is_free_return": true,
      "sold_date": null,
      "thumbnail": "https://i.ebayimg.com/images/g/0kgAAeSwSwhqaoR8/s-l500.webp",
      "shipping_to": "",
      "product_api_link": "https://api.dataguru.com/ebay/product?api_key=&product_id=336941445350"
    },
    {
      "position": 46,
      "itemId": "376410092100",
      "title": "2021 Apple M1 Pro MacBook Pro 14\" 16GB/512GB SSD - (Space Gray) A2442 w/Warranty",
      "subtitle": "2021 · 14.2 in",
      "is_new_listing": false,
      "seller": {
        "name": "tekdeals",
        "feedback": "92.7K",
        "extracted_feedback": 92700,
        "positive_feedback_percent": "99.9"
      },
      "condition": "Good - Refurbished",
      "is_sponsored": true,
      "rating": "4.5",
      "reviews": "",
      "reviews_link": "",
      "buying_format": "Buy It Now",
      "is_best_offer": false,
      "price": "$699.00",
      "extracted_price": 699,
      "extracted_price_max": null,
      "original_price": "$1,999.00",
      "extracted_original_price": 1999,
      "discount": "",
      "link": "https://www.ebay.com/itm/376410092100?_skw=macbook+pro&epid=6062543822&itmmeta=01M9WWXZQ7NA7RHRJDSD0RRYC6&hash=item57a3ca3244:g:Dn4AAeSw0lVo6XHF&itmprp=enc%3AAQALAAAA0CHNgUiiE%2FjQhlDTaMiAde8D89IvG4pfbw%2BuBCtJt7%2Fs%2FNZ7BmIbfzoV%2F%2B2GZ8EIRuK94vsnz9oBF3RKTky3BusQVwYEQgo2KmGqXWXjJ7kCLMf4OKjDj3SWlrbGgWzn5wfMh9Zjf9XI3gNXopIzUV5A%2BcHYv8BHAOEAz6RJsb3ev84RymxacFT1M6uKx5fLWbN7VC2oueeL4wReFd%2Fr1hAzcBoDu%2BCgqTfQJeI--GdTPbUzg51CsuegkQNrk0cdX7umj2sWSe7WHJTY279424M%3D%7Ctkp%3ABk9SR-7795zPaA",
      "items_sold": "735 sold",
      "extracted_items_sold": 735,
      "watchers": "",
      "extracted_watchers": null,
      "bids": null,
      "promotion": "",
      "stock_status": "Almost gone",
      "location": "Located in United States",
      "epid": "6062543822",
      "extensions": [
        "tekdeals 99.9% positive (92.7K)",
        "eBay Refurbished"
      ],
      "shipping": "Free delivery in 2-3 days",
      "extracted_shipping": 0,
      "delivery_days": "2-3",
      "is_free_return": true,
      "sold_date": null,
      "thumbnail": "https://i.ebayimg.com/images/g/Dn4AAeSw0lVo6XHF/s-l500.webp",
      "shipping_to": "",
      "product_api_link": "https://api.dataguru.com/ebay/product?api_key=&product_id=376410092100"
    }
  ],
  "popular_filters": [
    {
      "name": "32 GB",
      "parameter": "RAM%20Size=32%20GB",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&RAM%2520Size=32%2520GB"
    },
    {
      "name": "16 GB",
      "parameter": "RAM%20Size=16%20GB",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&RAM%2520Size=16%2520GB"
    },
    {
      "name": "64 GB",
      "parameter": "RAM%20Size=64%20GB",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&RAM%2520Size=64%2520GB"
    }
  ],
  "categories": [
    {
      "name": "Computers/Tablets & Networking",
      "id": 58058,
      "link": "https://www.ebay.com/sch/58058/i.html?_nkw=macbook+pro"
    },
    {
      "name": "Laptops & Netbooks",
      "id": 175672,
      "link": "https://www.ebay.com/sch/175672/i.html?_nkw=macbook+pro"
    },
    {
      "name": "PC Laptops & Netbooks",
      "id": 177,
      "link": "https://www.ebay.com/sch/177/i.html?_nkw=macbook+pro"
    }
  ],
  "related_searches": [
    {
      "query": "macbook air",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+air&_sop=12"
    },
    {
      "query": "macbook pro m1",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro+m1&_sop=12"
    },
    {
      "query": "macbook pro m3",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro+m3&_sop=12"
    }
  ],
  "inline_results": [
    {
      "title": "Trending auctions",
      "items": [
        {
          "title": "Apple MacBook Pro 15\" i7-7920HQ 16GB 512GB SSD Space Gray MPTR2LL/A 84% HealthOpens in a new window or tab",
          "price": "$111.50",
          "extracted_price": 111.5,
          "link": "https://www.ebay.com/itm/307325343147?_skw=macbook+pro&itmmeta=01M9WWXZT1VD4KMHR72Y086P0P&hash=item478e0495ab:g:q1AAAeSwdy9rGJML"
        },
        {
          "title": "Apple MacBook Pro 13in A2338 M1 8GB RAM 256GB SSD Silver (2020)Opens in a new window or tab",
          "price": "$350.00",
          "extracted_price": 350,
          "link": "https://www.ebay.com/itm/900155456511?_skw=macbook+pro&itmmeta=01M9WWXZT1T7KN7YJPHY968GHK&hash=itemd195723bff:g:KRcAAeSwleRrDcax"
        }
      ]
    },
    {
      "title": "Quality pre-owned picks",
      "items": [
        {
          "title": "Apple MacBook Pro 15\" 16GB 3.4Ghz i7 Retina 256GB SSD Monterey - 3 Year WarrantyOpens in a new window or tab",
          "price": "$439.00",
          "extracted_price": 439,
          "link": "https://www.ebay.com/itm/234367865493?_skw=macbook+pro&itmmeta=01M9WWXZT1ZM0NQQ7CN7SSA8Y4&hash=item369169d295:g:sYAAAOSwGcBjhTyv&itmprp=enc%3AAQALAAAA0CHNgUiiE%2FjQhlDTaMiAde%2Bllp2bVkBBwRZERQPdVEXATNi8gqiwTodWtOO%2BdaKfj%2Brw6%2BlYtSvTn%2FcwhpqBA3%2BIBeJt779qL6CLPD0JKRpxyaXNnmEmtz1xr%2BXRB5k3SP%2Bxz5qe8L40vfLFqdBdhVuMOIgqYee4hOrDXjsvZ8cXVFeXqxD%2BQvl%2Ba8baGStu8ayZ3NwrURAUE1y8gUPIXkjxM3Zb0TYr9FKPtKO%2F0tw4SI2Nk5yrjfhwmoge3gcKZGkmDbQHj6lse9bGT21lVtA%3D%7Ctkp%3ABlBMUKj995zPaA"
        },
        {
          "title": "Apple MacBook Pro 16\" 512GB SSD 16GB A2141 4.5Ghz i7 OS Tahoe - 1 Year WarrantyOpens in a new window or tab",
          "price": "$539.00",
          "extracted_price": 539,
          "link": "https://www.ebay.com/itm/236495878573?_skw=macbook+pro&itmmeta=01M9WWXZT1Z595H3968FCA39C5&hash=item371040b9ad:g:kpgAAeSwrxBqzVGI&itmprp=enc%3AAQALAAAA0CHNgUiiE%2FjQhlDTaMiAde%2FrAWj72Er5OgfXppNXBmnj9Fy0b%2BKObiZKbiscGj%2FmuNtu3CqRM9n3To092fS7jIykQeb3wweO0twoDXvgM2b1HSbnUkHOAn%2FkPY5npOe0UbQgMQTyQtYv9bk7XEdZfQeCHfc%2BOV7EfmfM80FPA52VKSg9Wsi5GZ8WZy2QvjfncxhcStSvbjz9H0WgPOGhRxgnSp2%2BhPqKRic9SpGTpUIaeaBItqmdD6AOPkmimV8MaGaWvGiRZSTqmoaG%2BLXiyp4%3D%7Ctkp%3ABlBMUKr995zPaA"
        }
      ]
    },
    {
      "title": "Other Popular Brands",
      "items": [
        {
          "title": "Dell Latitude 5430 10-Core i7-1255U 4.70GHz 512GB SSD 16GB RAM Win 11 Pro - READOpens in a new window or tab",
          "price": "$260.00",
          "extracted_price": 260,
          "link": "https://www.ebay.com/itm/407424609168?_skw=macbook+pro&itmmeta=01M9WWXZT1HFV6HGZ4XE4SJNRE&hash=item5edc662b90:g:qPcAAeSwX81rGrrb&itmprp=enc%3AAQALAAAA8CHNgUiiE%2FjQhlDTaMiAde8BZ8UCBtgIwwAl9nrsJtXDo8bkq9PSqfECvhnpNjEmrAMS9T7DQ5dVNJU6He2HF%2F1b6JfOjmlE4sm0D8%2BXRXXEigr%2F4p3G8uFWgaYHlAq4JnM6Oxq6uHVS%2FLYhvvArnBrSNhIHQET%2B0HWjegjv4I80FgN2IIqQqiT4juyKpBqPFx%2FzXVoHYxuXbWhKswNqo3jGVRakfGY6xYQGN%2FKdr6YI2inrZpRzoFoJm%2B4o8ZFMiwl%2Fwo8uEcgWcbBwECvh6lbxPAFc8eW6kPxcMIfh0UBumac8vHf5BQeS1fh12ZstFw%3D%3D%7Ctkp%3ABFBMqv33nM9o"
        },
        {
          "title": "HP EliteBook 840 G11 Core Ultra 5 125U 16GB RAM 512GB SSD 14\" Win 11 Pro TestedOpens in a new window or tab",
          "price": "$493.99",
          "extracted_price": 493.99,
          "link": "https://www.ebay.com/itm/227632015163?_skw=macbook+pro&itmmeta=01M9WWXZT19JT1M2PXCZY37JR2&hash=item34ffece73b:g:CVwAAeSwLSdrCYHc&itmprp=enc%3AAQALAAAA8CHNgUiiE%2FjQhlDTaMiAde%2FA1ujKLpx2cWl0dOBhbairXNp9z9JhgPS0%2F5v3aKAnjWCAs5OCXBbVZfLRkzo8USmIIV6QwEGB%2FwHUhtFYI5qCuV5EbDP%2BNxByLPpuxy4rSSHWKorToFtLKipIxr0Arj8gMHUiCi2Yom9OknGx9D26Xh1r3z%2Fp%2BuR3uJxQdMQKd6cHFDauXkJlH437J6xpxijpgFlafeNlFQWuBm1lXIuFyKPYW4P9aEoDriN7qJTmpR%2B5szueXZeg7KWhvI23WaXzSNCPszOU9fkQ%2B3tUt7aTRnDv1lWIpCdPXk19lcUxwQ%3D%3D%7Ctkp%3ABFBMqv33nM9o"
        }
      ]
    }
  ],
  "pagination": {
    "current": 1,
    "next": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=2",
    "other_pages": {
      "1": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=1",
      "2": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=2",
      "3": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=3",
      "4": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=4",
      "5": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=5&rt=nc",
      "6": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=6&rt=nc",
      "7": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=7&rt=nc",
      "8": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=8&rt=nc",
      "9": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=9&rt=nc",
      "10": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=10&rt=nc"
    }
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "eBay Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ebay/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "macbook pro"}'
```

## Related APIs

- [Amazon Product Details](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
- [Amazon Keyword Search](../../e-commerce/amazon-keyword-search/) (https://dataguru.cc/apis/amazon-keyword-search/)
- [Amazon Best Sellers](../../e-commerce/amazon-bestsellers/) (https://dataguru.cc/apis/amazon-bestsellers/)
- [Walmart Product Details](../../e-commerce/walmart-products-details/) (https://dataguru.cc/apis/walmart-products-details/)
- [Walmart Search](../../e-commerce/walmart-search/) (https://dataguru.cc/apis/walmart-search/)
- [eBay Product Details](../../e-commerce/ebay-product-details/) (https://dataguru.cc/apis/ebay-product-details/)
