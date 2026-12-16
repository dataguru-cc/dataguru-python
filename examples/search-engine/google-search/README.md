# Google Search API: Python example

Run a Google web search and get the organic results with titles, links and snippets.

A working Python example for the DataGuru **Google Search API**, a Google Search scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/google-search/
- Documentation: https://dataguru.cc/documentation/google-search/
- Endpoint: `POST https://api.dataguru.cc/api/v1/google/search`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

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
| `country` | string | no | Country code to localise results, e.g. us, gb, de. Default: `us`. |
| `language` | string | no | Interface language code, e.g. en, de, fr. Default: `en`. |
| `num_results` | integer | no | Number of organic results to return (1-50). Default: `10`. |
| `query` | string | yes | Search query, e.g. "what is dns". |
| `resolve_links` | boolean | no | Google links each result through a google.com/goto redirect. Set true to get each result's real URL instead; each link resolved is billed as one extra request at this API's price. Default: `False`. |

## Response

Top-level fields: `search_information`, `total_time_taken`, `ai_overview`, `inline_images`, `inline_videos`, `organic_results`, `related_searches`, `dmca_message`, `pagination`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "search_information": {
    "time_taken": 0.25,
    "total_results": 0,
    "query_displayed": "eiffel tower",
    "organic_results_state": "Results for exact spelling",
    "original_query_yields_zero_results": false,
    "url": "https://www.google.com/search?q=eiffel+tower&oq=eiffel+tower&gl=us&hl=en"
  },
  "total_time_taken": 19.53,
  "inline_videos": [
    {
      "title": "The Tower Paris Tried to Destroy | How Was It Built? YouTube · Diversity FL 1 week ago",
      "source": "YouTube",
      "date": "1 week ago",
      "thumbnail": "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==",
      "platform": "YouTube",
      "duration": "10:51",
      "position": 1
    },
    {
      "title": "Eiffel Tower — Full History | Paris, France YouTube · Param Kaur 1 month ago",
      "source": "YouTube",
      "date": "1 month ago",
      "thumbnail": "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==",
      "platform": "YouTube",
      "duration": "3:49",
      "position": 2
    },
    {
      "title": "The Eiffel Tower: The Entire History in 10 Minutes YouTube · History in Minutes 1 week ago",
      "source": "YouTube",
      "date": "1 week ago",
      "thumbnail": "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==",
      "platform": "YouTube",
      "duration": "8:09",
      "position": 3
    }
  ],
  "organic_results": [
    {
      "title": "The Eiffel Tower: A Globally Recognized Parisian Icon",
      "link": "https://www.google.com/goto?url=CAESkQEBxCJF11Kg3wW8wHNWnPXammNNeot1GlJeUXAYlXP7V1du58PHPqMBr9fX_eatyHzg8dZEwaTXhzKWbc2Rizwr40XdpXYN-R41VL2dqkmgxn0f1APsqNmBX1SGAILaNU69IFrTImITOgd7CDOmbFxfo4P_tD4Fu8rajsuiLkSFKhFGHFTBrPTR7U84TZw8_h_p&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw",
      "domain": "jetsetteralerts.com",
      "displayed_link": "https://www.jetsetteralerts.com",
      "favicon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://jetsetteralerts.com&client=AIM&size=128&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "source": "Jetsetter Alerts",
      "snippet": "Built for the 1889 World's Fair , this marvel of engineering offers stunning views, unique dining experiences, and seasonal displays that captivate tourists",
      "highlighted_keywords": [
        "Built for the 1889 World's Fair"
      ],
      "inline_snippet": null,
      "rank": 1,
      "page_rank": 1,
      "redirect_link": "https://www.google.com/goto?url=CAESkQEBxCJF11Kg3wW8wHNWnPXammNNeot1GlJeUXAYlXP7V1du58PHPqMBr9fX_eatyHzg8dZEwaTXhzKWbc2Rizwr40XdpXYN-R41VL2dqkmgxn0f1APsqNmBX1SGAILaNU69IFrTImITOgd7CDOmbFxfo4P_tD4Fu8rajsuiLkSFKhFGHFTBrPTR7U84TZw8_h_p&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw"
    },
    {
      "title": "Eiffel Tower: The Ultimate Visitor's Guide",
      "link": "https://www.google.com/goto?url=CAESbAHEIkXXjli8G22iOgvILJrxkHqHr5pH39OAnqSZmE68_-z6dPjGriUZxKS1FZ1FWWrYqTNYY-kIi1UmOSwhfq_pl3C6vX7ecXcFWYJn72r0O8AX66k7_07tnDowp4ekOeZnidGftG5qAXDoGA&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw",
      "domain": "headout.com",
      "displayed_link": "https://www.headout.com",
      "favicon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://headout.com&client=AIM&size=128&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "source": "Headout",
      "snippet": "Mar 5, 2020 — You can scale the Tower in almost 20-30 minutes , The stairs are open from 9:30 AM to 6:30 PM. Tower is open until 12:45 am. climb 328 steps to",
      "highlighted_keywords": [
        "You can scale the Tower in almost 20-30 minutes"
      ],
      "inline_snippet": null,
      "rank": 3,
      "page_rank": 3,
      "redirect_link": "https://www.google.com/goto?url=CAESbAHEIkXXjli8G22iOgvILJrxkHqHr5pH39OAnqSZmE68_-z6dPjGriUZxKS1FZ1FWWrYqTNYY-kIi1UmOSwhfq_pl3C6vX7ecXcFWYJn72r0O8AX66k7_07tnDowp4ekOeZnidGftG5qAXDoGA&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw"
    },
    {
      "title": "Eiffel Tower Paris: Tickets, Opening Hours & Tips",
      "link": "https://www.google.com/goto?url=CAESegHEIkXXTRwEiq6P0tyhDelBrqDa59ysB4xoQ3oiWxlwPVILN7Hslo8VUYxpEmOgjvlsVekc_8kEjGFnKCDofWLEXeLyFs-EiLHISmuZvq856JqeyEtBdcaL_ufHbirXnHU3YfEHmKoRr-AiIdthzj5PHzUaWgFwmqob&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw",
      "domain": "discoverparis.info",
      "displayed_link": "https://www.discoverparis.info",
      "favicon": "https://encrypted-tbn0.gstatic.com/faviconV2?url=https://discoverparis.info&client=AIM&size=128&type=FAVICON&fallback_opts=TYPE,SIZE,URL",
      "source": "discoverparis.info",
      "snippet": "The Eiffel Tower is the tallest structure in Paris and the city's most visited paid attraction, drawing nearly seven million visitors a year. Read more",
      "highlighted_keywords": [
        "The Eiffel Tower is the tallest structure in Paris"
      ],
      "inline_snippet": "4.2",
      "rank": 7,
      "page_rank": 7,
      "redirect_link": "https://www.google.com/goto?url=CAESegHEIkXXTRwEiq6P0tyhDelBrqDa59ysB4xoQ3oiWxlwPVILN7Hslo8VUYxpEmOgjvlsVekc_8kEjGFnKCDofWLEXeLyFs-EiLHISmuZvq856JqeyEtBdcaL_ufHbirXnHU3YfEHmKoRr-AiIdthzj5PHzUaWgFwmqob&gsessionid=aSuCZlMhQSMswTsfNSap3Er9i0-rFSdrDfeYvtRucWtuYdZnqOWRTw"
    }
  ],
  "dmca_message": {
    "text": "",
    "links": []
  },
  "pagination": {
    "current": "1",
    "next": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=10&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8NMDegQIZRAU",
    "page_no": {
      "2": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=10&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAE",
      "3": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=20&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAG",
      "4": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=30&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAI",
      "5": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=40&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAK",
      "6": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=50&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAM",
      "7": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=60&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAO",
      "8": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=70&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAQ",
      "9": "https://www.google.com/search?q=eiffel+tower&sca_esv=735863b49be0b17d&hl=en&gl=us&sxsrf=AKL5yDi0r1pp83rYswsb9wHjd301vJlIuw:1797340831161&ei=nz4ha6n4CMLKkPIPt820uAg&start=80&sa=N&sstk=AYl2yk8oYFfKmF2tT43_vIYcxNsk2iXJbIF2ydO6XAA0nxi93B0DBgmJAp3B9W5HvxozH-c__rjd9utm25o8fR93GQfKOmJ0BQuxNw&ved=2ahUKEwjpw5-uwNWYAxVCJUQIHbcmDYcQ8tMDegQIZRAS"
    }
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Google Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/google/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "what is dns"}'
```

## Related APIs

- [Google Images](../../search-engine/google-images/) (https://dataguru.cc/apis/google-images/)
- [Google News](../../search-engine/google-news/) (https://dataguru.cc/apis/google-news/)
- [Google Shopping](../../search-engine/google-shopping/) (https://dataguru.cc/apis/google-shopping/)
- [Brave Web Search](../../search-engine/brave-web-search/) (https://dataguru.cc/apis/brave-web-search/)
- [Amazon Product Search](../../e-commerce/amazon-products-search/) (https://dataguru.cc/apis/amazon-products-search/)
