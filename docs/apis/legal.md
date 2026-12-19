# Legal APIs

Python examples for DataGuru's legal APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## California Attorneys API

Search licensed attorneys of the State Bar of California by bar number, name, location, practice area or law school. Returns license status, admission date, contact details, practice areas, languages, certified specialties and disciplinary history.

- API page: [https://dataguru.cc/apis/california-attorneys/](https://dataguru.cc/apis/california-attorneys/)
- Endpoint: `GET https://api.dataguru.cc/api/v1/california/attorneys`
- Price: $0.001 per record returned ($1.00 per 1,000)
- Example: [examples/legal/california-attorneys](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/legal/california-attorneys)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "california-attorneys",
            last_name="Smith",
            city="San Francisco",
            page_size=5,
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
| `bar_number` | string | no | State Bar number, e.g. 115321. |
| `city` | string | no | City of the registered address, e.g. Los Angeles. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `law_school` | string | no | Part of the law school name, e.g. Stanford. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `practice_area` | string | no | Exact practice area as listed by the State Bar, e.g. Immigration. |
| `q` | string | no | Free-text search across name, firm, city, practice areas, law school and bar number. |
| `state` | string | no | Two-letter state of the registered address, e.g. CA. |
| `zip` | string | no | ZIP code or its beginning, e.g. 900. |

## Florida Attorneys API

Search every member of The Florida Bar by bar number, name, firm, city, ZIP or standing. Returns firm, full address, office, cell and fax numbers, email, membership status and eligibility to practise. Refreshed weekly from the Bar's public member directory.

- API page: [https://dataguru.cc/apis/florida-attorneys/](https://dataguru.cc/apis/florida-attorneys/)
- Endpoint: `GET https://api.dataguru.cc/api/v1/florida/attorneys`
- Price: $0.001 per record returned ($1.00 per 1,000)
- Example: [examples/legal/florida-attorneys](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/legal/florida-attorneys)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "florida-attorneys",
            last_name="Garcia",
            city="Miami",
            page_size=5,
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
| `bar_number` | string | no | Florida Bar number, e.g. 864366. |
| `city` | string | no | City of the address on file, e.g. Miami. |
| `firm` | string | no | Part of the firm or organisation name, e.g. Greenberg. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `q` | string | no | Free-text search across name, firm and city. |
| `state` | string | no | Two-letter state of the address on file, e.g. FL or NY. |
| `status` | string | no | Membership status, e.g. Member in Good Standing, Retired, Inactive. |
| `zip` | string | no | ZIP code or its beginning, e.g. 331. |

## New York Attorneys API

Search every attorney registered in New York State by registration number, name, firm location, county, law school or registration status. Returns firm, full address, phone, year admitted, judicial department, law school and current registration status. Refreshed weekly from the official NYS Attorney Registration database.

- API page: [https://dataguru.cc/apis/new-york-attorneys/](https://dataguru.cc/apis/new-york-attorneys/)
- Endpoint: `GET https://api.dataguru.cc/api/v1/new-york/attorneys`
- Price: $0.001 per record returned ($1.00 per 1,000)
- Example: [examples/legal/new-york-attorneys](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/legal/new-york-attorneys)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "new-york-attorneys",
            last_name="Smith",
            city="Brooklyn",
            page_size=5,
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
| `bar_number` | string | no | NYS attorney registration number, e.g. 6399174. |
| `city` | string | no | City of the registered address, e.g. Brooklyn. |
| `county` | string | no | New York county of the registered address, e.g. Kings. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `law_school` | string | no | Part of the law school name, e.g. Columbia. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `q` | string | no | Free-text search across name, firm, city and law school. |
| `state` | string | no | Two-letter state of the registered address, e.g. NY or NJ. |
| `status` | string | no | Registration status, e.g. Currently registered, Delinquent, Retired. |
| `zip` | string | no | ZIP code or its beginning, e.g. 100. |

## Pennsylvania Attorneys API

Search every attorney registered in Pennsylvania by attorney ID, name, employer, city, county, ZIP or status. Returns admission date, registration status, employer, address, phone, disciplinary district and whether public discipline exists. Refreshed weekly from the Disciplinary Board's attorney register.

- API page: [https://dataguru.cc/apis/pennsylvania-attorneys/](https://dataguru.cc/apis/pennsylvania-attorneys/)
- Endpoint: `GET https://api.dataguru.cc/api/v1/pennsylvania/attorneys`
- Price: $0.001 per record returned ($1.00 per 1,000)
- Example: [examples/legal/pennsylvania-attorneys](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/legal/pennsylvania-attorneys)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "pennsylvania-attorneys",
            city="Philadelphia",
            page_size=5,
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
| `admission_year` | integer | no | Year admitted in Pennsylvania, e.g. 2015. |
| `bar_number` | string | no | Pennsylvania attorney ID, e.g. 77706. |
| `city` | string | no | City of the address on file, e.g. Philadelphia. |
| `county` | string | no | County of the address on file, e.g. Allegheny. |
| `firm` | string | no | Part of the employer or firm name, e.g. Dechert. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `q` | string | no | Free-text search across name, employer, city and county. |
| `state` | string | no | Two-letter state of the address on file, e.g. PA or NJ. |
| `status` | string | no | Registration status, e.g. Active, Inactive, Retired, Administrative Suspension. |
| `zip` | string | no | ZIP code or its beginning, e.g. 191. |

## Texas Attorneys API

Search every member of the State Bar of Texas by bar card number, name, firm, city, ZIP, practice area, law school or status. Returns license date and status, firm, address, phone, website, practice areas, courts of admittance, law school and public discipline. Refreshed weekly from the Bar's public directory.

- API page: [https://dataguru.cc/apis/texas-attorneys/](https://dataguru.cc/apis/texas-attorneys/)
- Endpoint: `GET https://api.dataguru.cc/api/v1/texas/attorneys`
- Price: $0.001 per record returned ($1.00 per 1,000)
- Example: [examples/legal/texas-attorneys](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/legal/texas-attorneys)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "texas-attorneys",
            city="Houston",
            page_size=5,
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
| `admission_year` | integer | no | Year first licensed in Texas, e.g. 2015. |
| `bar_number` | string | no | Texas bar card number, e.g. 24138951. |
| `city` | string | no | City of the address on file, e.g. Houston. |
| `firm` | string | no | Part of the firm or organisation name, e.g. Greenberg. |
| `first_name` | string | no | First name or its beginning. |
| `last_name` | string | no | Last name or its beginning, e.g. Smi. |
| `law_school` | string | no | Part of the law school name, e.g. Baylor. |
| `page` | integer | no | Page number (default 1). |
| `page_size` | integer | no | Results per page, 1-100 (default 20). |
| `practice_area` | string | no | Practice area, e.g. Family, Criminal or Intellectual Property. |
| `q` | string | no | Free-text search across name, firm, city, law school and practice areas. |
| `state` | string | no | Two-letter state of the address on file, e.g. TX. |
| `status` | string | no | License status, e.g. Eligible to Practice in Texas, Inactive, Deceased. |
| `zip` | string | no | ZIP code or its beginning, e.g. 770. |
