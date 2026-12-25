# WIPO Trademark Details API: Python example

Extract international trademark registration details, designated countries, classes, and real-time transaction history from WIPO Madrid Monitor.

A working Python example for the DataGuru **WIPO Trademark Details API**, a WIPO scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/wipo-trademark-details/
- Documentation: https://dataguru.cc/documentation/wipo-trademark-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/wipo/trademark-details`
- Price: $0.0018 per successful request ($1.80 per 1,000). New accounts get $1.00 of free credit.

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
| `include_history` | boolean | no | Include real-time transaction history from Madrid Monitor Default: `True`. |
| `target` | string | yes | Madrid International Registration Number (IRN), document ID, or Madrid Monitor URL (e.g. 652471, ROM.0652471) |

## Response

Top-level fields: `id`, `international_registration_number`, `wordmark`, `status`, `origin_country`, `registration_date`, `expiration_date`, `notification_date`, `holders`, `holder_country`, `holder_address`, `representatives`, `representative_country`, `representative_address`, `nice_classes`, `vienna_classes`, `designated_countries`, `basic_application_numbers`, `basic_registration_numbers`, `source`, `total_matches`, `transaction_history`, `image_url`, `url`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "id": "ROM.0652471",
  "international_registration_number": "652471",
  "wordmark": "NIKE",
  "status": "ACT",
  "origin_country": "ES",
  "registration_date": "1996-04-16",
  "expiration_date": "2036-04-16",
  "notification_date": "2008-01-25",
  "holders": [
    "CAMPOMAR, S.L."
  ],
  "holder_country": [
    "ES"
  ],
  "holder_address": [
    "avenida de España 9 E-11701 CEUTA ES",
    "ES"
  ],
  "representatives": [
    "HERRERO & ASOCIADOS"
  ],
  "representative_country": [
    "ES"
  ],
  "representative_address": [
    "Edificio Aqua. Calle Agustín de Foxá, 4-10 E-28036 Madrid ES",
    "ES"
  ],
  "nice_classes": [
    "3"
  ],
  "vienna_classes": [],
  "designated_countries": [
    "SG",
    "AT",
    "BG",
    "CU",
    "DZ"
  ],
  "basic_application_numbers": [],
  "basic_registration_numbers": [
    "1.226.437"
  ],
  "source": "ROM",
  "image_url": null,
  "url": "https://www3.wipo.int/madrid/monitor/en/#doc=ROM.0652471",
  "total_matches": 1,
  "transaction_history": [
    {
      "transaction_type": "EN",
      "description": "New application",
      "interested_office": "ES",
      "registration_date": "19960422",
      "notification_date": "19960509",
      "status": null,
      "status_date": null,
      "gazette_number": "1996/2",
      "document_id": "85454501"
    },
    {
      "transaction_type": "RF",
      "description": "Refusal",
      "interested_office": "CU",
      "registration_date": null,
      "notification_date": null,
      "status": "A",
      "status_date": "19961217",
      "gazette_number": null,
      "document_id": "94970801"
    },
    {
      "transaction_type": "RF",
      "description": "Refusal",
      "interested_office": "CU",
      "registration_date": "19970117",
      "notification_date": "19970120",
      "status": null,
      "status_date": null,
      "gazette_number": "1997/1",
      "document_id": "98871201"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "WIPO Trademark Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/wipo/trademark-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "652471"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
