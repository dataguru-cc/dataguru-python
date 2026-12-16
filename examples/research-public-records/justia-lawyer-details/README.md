# Justia Lawyer Details API: Python example

Get a lawyer's Justia profile, including firm, offices, phone, website, ratings, practice areas, bar admissions, education, experience, awards, associations, languages and fees.

A working Python example for the DataGuru **Justia Lawyer Details API**, a Justia scraper API that returns clean JSON. DataGuru runs the scraping, proxies and retries; you send one request.

- API page: https://dataguru.cc/apis/justia-lawyer-details/
- Documentation: https://dataguru.cc/documentation/justia-lawyer-details/
- Endpoint: `POST https://api.dataguru.cc/api/v1/justia/lawyers/details`
- Price: $0.0022 per successful request ($2.20 per 1,000). New accounts get $1.00 of free credit.

## Run it

```bash
pip install dataguru-sdk
export DATAGURU_API_KEY="your key"   # from https://dashboard.dataguru.cc
python example.py
```

The example first calls [Justia Lawyer Search](../../research-public-records/justia-lawyer-search/) to find a `profile_url`, then passes it to this API. Both calls are billed.

See [`example.py`](example.py).

## Parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full Justia lawyer profile URL (e.g. https://lawyers.justia.com/lawyer/michael-eric-kraut-154028). |

## Response

Top-level fields: `profile_id`, `name`, `profile_url`, `photo_url`, `listing_tier`, `firm`, `phone`, `website`, `rating`, `rating_label`, `peer_reviews`, `client_reviews`, `years_experience`, `highlights`, `job_titles`, `biography`, `practice_areas`, `jurisdictions`, `offices`, `experience`, `education`, `awards`, `associations`, `languages`, `fees`, `video_conferencing`, `websites`, `social_profiles`, `badges`, `error`, plus `_metadata`.
The shape below comes from the API's published schema. Values are type placeholders, not real data.

```json
{
  "profile_id": 154028,
  "name": "Michael Eric Kraut",
  "profile_url": "https://lawyers.justia.com/lawyer/michael-eric-kraut-154028",
  "photo_url": "https://justatic.com/profile-images/154028-1771530283-s.jpeg",
  "listing_tier": "Premium",
  "firm": "Kraut Law Group Criminal & DUI Lawyers",
  "phone": "+1 555-0100",
  "website": "https://www.losangelescriminallawyer.pro/",
  "rating": 10.0,
  "rating_label": "Top Rated Lawyer 10/10",
  "peer_reviews": 1,
  "client_reviews": 12,
  "years_experience": 33,
  "highlights": [
    "33 Years of experience",
    "Criminal Law, DUI & DWI, White Collar Crime...",
    "California, Texas"
  ],
  "job_titles": [
    "President",
    "Deputy District Attorney",
    "Associate Attorney"
  ],
  "biography": "Michael Kraut has practiced law and tried cases for over 30 years and is one of the most highly rated criminal defense attorneys in Los Angeles, with a reputation that reaches well beyond California. Michael established Kraut Law Group Criminal & DUI Lawyers to represent private citizens, professionals, corporate executives, and businesses that are the subject of a criminal inquiry or prosecution…",
  "practice_areas": [
    {
      "name": "Criminal Law",
      "sub_areas": [
        "Criminal Appeals",
        "Drug Crimes",
        "Expungement",
        "Fraud",
        "Gun Crimes"
      ]
    },
    {
      "name": "DUI & DWI",
      "sub_areas": []
    },
    {
      "name": "Domestic Violence",
      "sub_areas": [
        "Domestic Violence Criminal Defense",
        "Domestic Violence Restraining Orders"
      ]
    }
  ],
  "jurisdictions": [
    {
      "jurisdiction": "California",
      "admitted_by": "State Bar of California",
      "bar_number": "167623",
      "admitted_since": 1993
    },
    {
      "jurisdiction": "Texas",
      "admitted_by": "State Bar of Texas",
      "bar_number": "24054869",
      "admitted_since": 2006
    }
  ],
  "offices": [
    {
      "name": "Kraut Law Group Criminal & DUI Lawyers",
      "note": "Meeting Location for Elderly or Disabled Clients",
      "street": "790 East Colorado Boulevard, 9th Floor",
      "city": "Pasadena",
      "region": "CA",
      "postal_code": "91101",
      "phone": "+1 555-0100",
      "latitude": 34.1455104,
      "longitude": -118.1340422,
      "hours": [
        {
          "day": "Monday",
          "hours": "Open 24 hours"
        },
        {
          "day": "Tuesday",
          "hours": "Open 24 hours"
        }
      ]
    },
    {
      "name": "Kraut Law Group Criminal & DUI Lawyers",
      "note": "Meeting Location for Elderly or Disabled Clients",
      "street": "121 W Lexington Dr",
      "city": "Glendale",
      "region": "CA",
      "postal_code": "91203",
      "phone": "+1 555-0100",
      "latitude": 34.1523634,
      "longitude": -118.2561342,
      "hours": [
        {
          "day": "Monday",
          "hours": "Open 24 hours"
        },
        {
          "day": "Tuesday",
          "hours": "Open 24 hours"
        }
      ]
    },
    {
      "name": "Kraut Law Group Criminal & DUI Lawyers",
      "note": "Meeting Location for Elderly or Disabled Clients",
      "street": "2600 West Olive Avenue, 5th Floor",
      "city": "Burbank",
      "region": "CA",
      "postal_code": "91505",
      "phone": "+1 555-0100",
      "latitude": 34.1597964,
      "longitude": -118.3302873,
      "hours": [
        {
          "day": "Monday",
          "hours": "Open 24 hours"
        },
        {
          "day": "Tuesday",
          "hours": "Open 24 hours"
        }
      ]
    }
  ],
  "experience": [
    {
      "title": "President",
      "organization": "Kraut Law Group Criminal & DUI Lawyers, Inc.",
      "years": null,
      "details": "Los Angeles Criminal & DUI Lawyers"
    },
    {
      "title": "Deputy District Attorney",
      "organization": "Los Angeles County District Attorney's Office",
      "years": "1994-2008",
      "details": "Senior trial prosecutor"
    },
    {
      "title": "Associate Attorney",
      "organization": "Lewis D'Amato",
      "years": "1993"
    }
  ],
  "education": [
    {
      "school": "Harvard Law School",
      "degree": null,
      "years": "1992-1993"
    },
    {
      "school": "Case Western Reserve University School of Law",
      "degree": "J.D. (1993)",
      "years": "1990-1992"
    },
    {
      "school": "Cornell University",
      "degree": "B.S. (1988)",
      "years": "1984-1988"
    }
  ],
  "awards": [
    {
      "award": "Super Lawyer",
      "issuer": "Super Lawyers",
      "year": 2027,
      "details": "Selected to Super Lawyers for 2027"
    },
    {
      "award": "Rated 10 out of 10",
      "issuer": "Avvo Top Rated",
      "year": 2026,
      "details": "Avvo Top Rated 10 out of 10 - 2014-2026."
    },
    {
      "award": "Victim's support",
      "issuer": "Justice for Homicide Victims",
      "year": 2006,
      "details": "For successful trial result"
    }
  ],
  "associations": [
    {
      "organization": "National Criminal Defense College",
      "role": "Attorney Member",
      "years": null
    },
    {
      "organization": "Los Angeles County Bar Association",
      "role": "Member",
      "years": null
    },
    {
      "organization": "Beverly Hills Bar Association",
      "role": "Member",
      "years": null
    }
  ],
  "languages": [
    {
      "language": "English",
      "proficiency": "Spoken, Written"
    }
  ],
  "fees": [
    "Free Consultation",
    "Credit Cards Accepted We accept MasterCard, Visa, American Express, and Discover."
  ],
  "video_conferencing": [
    "FaceTime",
    "Skype"
  ],
  "websites": [
    {
      "type": "Website",
      "url": "https://www.losangelescriminallawyer.pro/",
      "description": "Kraut Law Group Criminal & DUI Lawyers, Inc. Website"
    },
    {
      "type": "Website",
      "url": "https://www.losangelescriminallawyer.pro/michael-e-kraut-managing-attorney.html",
      "description": "Michael E. Kraut's Criminal Defense Website Profile"
    },
    {
      "type": "Blog",
      "url": "http://www.losangelescriminaldefenseattorneyblog.com/",
      "description": "Los Angeles Criminal Defense Attorney Blog"
    }
  ],
  "social_profiles": [
    {
      "network": "Facebook",
      "url": "https://www.facebook.com/people/Kraut-Law-Group-Criminal-DUI-Lawyers/100070079852952/"
    },
    {
      "network": "X",
      "url": "https://x.com/LACrimeLawyer"
    },
    {
      "network": "LinkedIn",
      "url": "https://www.linkedin.com/in/michaelkraut/"
    }
  ],
  "badges": [
    "Claimed Lawyer Profile",
    "Offers Video Conferencing",
    "Q&A",
    "LII Platinum",
    "Social Media"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Justia Lawyer Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

## cURL

```bash
curl -X POST "https://api.dataguru.cc/api/v1/justia/lawyers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "URL_FROM_SEARCH"}'
```

## Related APIs

- [Google Scholar Article Search](../../research-public-records/googlescholar-article-search/) (https://dataguru.cc/apis/googlescholar-article-search/)
- [Google Scholar Author Details](../../research-public-records/googlescholar-author-details/) (https://dataguru.cc/apis/googlescholar-author-details/)
- [PubMed Article Search](../../research-public-records/pubmed-article-search/) (https://dataguru.cc/apis/pubmed-article-search/)
- [PubMed Article Details](../../research-public-records/pubmed-article-details/) (https://dataguru.cc/apis/pubmed-article-details/)
- [arXiv Paper Search](../../research-public-records/arxiv-paper-search/) (https://dataguru.cc/apis/arxiv-paper-search/)
- [arXiv Paper Details](../../research-public-records/arxiv-paper-details/) (https://dataguru.cc/apis/arxiv-paper-details/)
