# Jobs & B2B APIs

Python examples for DataGuru's jobs & b2b APIs. Each one links to a runnable script in the [GitHub repository](https://github.com/dataguru-cc/dataguru-python/tree/main/examples) and to the API's page on dataguru.cc.

## Crunchbase Organization Details API

Get a company's Crunchbase profile from its Crunchbase organization URL, including description, website, headquarters, industries, employee range, rank, founders, key people, funding rounds, investors, investments, acquisitions, similar companies, news and contact links.

- API page: [https://dataguru.cc/apis/crunchbase-organization-details/](https://dataguru.cc/apis/crunchbase-organization-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/crunchbase/organizations/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/crunchbase-organization-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/crunchbase-organization-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "crunchbase-organization-details",
            organization_url="https://www.crunchbase.com/organization/stripe",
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
| `organization_url` | string | yes | Full Crunchbase organization URL (e.g. https://www.crunchbase.com/organization/stripe). |

## Crunchbase Organization Search API

Search Crunchbase by company name or keyword and get matching organizations with their Crunchbase URLs, permalinks, short descriptions and logos.

- API page: [https://dataguru.cc/apis/crunchbase-organization-search/](https://dataguru.cc/apis/crunchbase-organization-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/crunchbase/organizations/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/jobs-b2b/crunchbase-organization-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/crunchbase-organization-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "crunchbase-organization-search",
            query="stripe",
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
| `limit` | integer | no | Maximum number of organizations to return (1-25). Default: `10`. |
| `query` | string | yes | Company name or keywords, e.g. "stripe" |

## Fiverr Gig Details API

Get a Fiverr gig from its URL, including description, packages with prices and delivery times, gallery, FAQ, tags, rating breakdown, recent reviews and the seller's profile.

- API page: [https://dataguru.cc/apis/fiverr-gig-details/](https://dataguru.cc/apis/fiverr-gig-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/fiverr/gigs/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/fiverr-gig-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/fiverr-gig-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "fiverr-gig-details",
            gig_url="https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design",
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
| `gig_url` | string | yes | Full Fiverr gig URL (e.g. https://www.fiverr.com/thedesignaffair/design-minimalist-logo-design). |

## Fiverr Gig Search API

Search Fiverr gigs by keyword and get matching services with titles, starting prices, delivery times, ratings, review counts, images, attributes and seller details.

- API page: [https://dataguru.cc/apis/fiverr-gig-search/](https://dataguru.cc/apis/fiverr-gig-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/fiverr/gigs/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/jobs-b2b/fiverr-gig-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/fiverr-gig-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "fiverr-gig-search",
            query="logo design",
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
| `limit` | integer | no | Maximum number of gigs to return (up to 96). Default: `24`. |
| `query` | string | yes | Service keywords, e.g. "logo design" |

## Glassdoor Company Interviews API

Get a company's Glassdoor interview insights from its Glassdoor URL, including average difficulty, experience and source breakdowns, interview counts, company profile and recent interview reports.

- API page: [https://dataguru.cc/apis/glassdoor-company-interviews/](https://dataguru.cc/apis/glassdoor-company-interviews/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/interviews`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/glassdoor-company-interviews](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/glassdoor-company-interviews)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "glassdoor-company-interviews",
            company_url="https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm",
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
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Interview/Google-Interview-Questions-E9079.htm). The company's Reviews, Salary or Overview page URL also works. |

## Glassdoor Company Reviews API

Get a company's Glassdoor employee ratings from its Glassdoor URL, including overall and category ratings, rating distributions, CEO approval, review counts, company profile and featured employee reviews with pros and cons.

- API page: [https://dataguru.cc/apis/glassdoor-company-reviews/](https://dataguru.cc/apis/glassdoor-company-reviews/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/reviews`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/glassdoor-company-reviews](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/glassdoor-company-reviews)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "glassdoor-company-reviews",
            company_url="https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm",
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
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Reviews/Google-Reviews-E9079.htm). The company's Salary, Interview or Overview page URL also works. |

## Glassdoor Company Salaries API

Get a company's Glassdoor salary report from its Glassdoor URL, with base and total pay percentiles for its most-reported job titles, salary counts and company profile.

- API page: [https://dataguru.cc/apis/glassdoor-company-salaries/](https://dataguru.cc/apis/glassdoor-company-salaries/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/glassdoor/companies/salaries`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/glassdoor-company-salaries](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/glassdoor-company-salaries)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "glassdoor-company-salaries",
            company_url="https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm",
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
| `company_url` | string | yes | Glassdoor company URL (e.g. https://www.glassdoor.com/Salary/Google-Salaries-E9079.htm). The company's Reviews, Interview or Overview page URL also works. |

## LinkedIn Company API

Scrape a LinkedIn company page for name, website, industry, headquarters, size, employee count and affiliated pages.

- API page: [https://dataguru.cc/apis/linkedin-company/](https://dataguru.cc/apis/linkedin-company/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/company`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/linkedin-company](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/linkedin-company)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "linkedin-company",
            company_url="https://www.linkedin.com/company/stripe",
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
| `company_url` | string | yes | LinkedIn company URL or vanity slug, e.g. https://www.linkedin.com/company/stripe |

## LinkedIn Job API

Scrape a LinkedIn job posting for title, company, location, workplace type, seniority, employment type, applicants, compensation and description.

- API page: [https://dataguru.cc/apis/linkedin-job/](https://dataguru.cc/apis/linkedin-job/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/job`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/linkedin-job](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/linkedin-job)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        # Replace the example value with a real one before running.
        data = dg.call(
            "linkedin-job",
            job_url="https://www.linkedin.com/jobs/view/<job-id>",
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
| `job_url` | string | yes | LinkedIn job URL or numeric job id, e.g. https://www.linkedin.com/jobs/view/3984521781 |

## LinkedIn Post API

Scrape a public LinkedIn post or Pulse article for text, author, timestamp and reaction counts when available.

- API page: [https://dataguru.cc/apis/linkedin-post/](https://dataguru.cc/apis/linkedin-post/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/post`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/linkedin-post](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/linkedin-post)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        # Replace the example value with a real one before running.
        data = dg.call(
            "linkedin-post",
            post_url="https://www.linkedin.com/posts/<post-slug>",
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
| `post_url` | string | yes | LinkedIn post, feed update, or pulse article URL. |

## LinkedIn Profile API

Scrape a public LinkedIn profile for identity, about text, experience, education and published articles.

- API page: [https://dataguru.cc/apis/linkedin-profile/](https://dataguru.cc/apis/linkedin-profile/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/linkedin/profile`
- Price: $0.0025 per successful request ($2.50 per 1,000)
- Example: [examples/jobs-b2b/linkedin-profile](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/linkedin-profile)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        # Replace the example value with a real one before running.
        data = dg.call(
            "linkedin-profile",
            profile_url="https://www.linkedin.com/in/<profile>",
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
| `profile_url` | string | yes | Public LinkedIn profile URL or vanity slug, e.g. https://www.linkedin.com/in/williamhgates |

## Monster Job Details API

Get the full details of a Monster.com job posting from its URL, including the job description, company, locations, salary, employment type, posting and expiry dates, and apply link.

- API page: [https://dataguru.cc/apis/monster-job-details/](https://dataguru.cc/apis/monster-job-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/monster/jobs/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/monster-job-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/monster-job-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `job_url` | string | yes | Full Monster job URL (e.g. https://www.monster.com/job-openings/product-manager-new-york-ny--cf3815a4-2c84-4bb4-a180-ae2e8eb7f8f1). |

## Monster Job Search API

Search Monster.com job listings by keyword and location and get matching jobs with titles, companies, locations, salaries, employment types, posting dates, summaries and apply links.

- API page: [https://dataguru.cc/apis/monster-job-search/](https://dataguru.cc/apis/monster-job-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/monster/jobs/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Example: [examples/jobs-b2b/monster-job-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/monster-job-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "monster-job-search",
            query="product manager",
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
| `limit` | integer | no | Maximum number of jobs to return (up to 20). Default: `20`. |
| `location` | string | no | US city, state or ZIP code to search around, e.g. "New York, NY". Leave empty to search all of the US. |
| `query` | string | yes | Job title, skill or keywords, e.g. "product manager" |

## PitchBook Latest News API

Get the latest PitchBook news articles and research reports on venture capital, private equity, M&A and credit, with headlines, topics, dates, summaries and article URLs.

- API page: [https://dataguru.cc/apis/pitchbook-news-latest/](https://dataguru.cc/apis/pitchbook-news-latest/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/news/latest`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/jobs-b2b/pitchbook-news-latest](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/pitchbook-news-latest)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call("pitchbook-news-latest")
    print(json.dumps(data, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of articles to return (1-60). Default: `20`. |
| `topic` | string | no | Optional news section, e.g. "venture-capital", "private-equity", "credit" or "artificial-intelligence". Leave empty for the main news page. |

## PitchBook News Article Details API

Get a PitchBook news article or report page from its URL, including headline, sub-headline, authors, publish date, section, tags, lead image and full article text.

- API page: [https://dataguru.cc/apis/pitchbook-news-details/](https://dataguru.cc/apis/pitchbook-news-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/news/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/pitchbook-news-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/pitchbook-news-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "pitchbook-news-details",
            article_url="https://pitchbook.com/news/articles/unicorn-startups-list-trends",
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
| `article_url` | string | yes | Full PitchBook news article URL (e.g. https://pitchbook.com/news/articles/unicorn-startups-list-trends). |

## PitchBook Profile Details API

Get a company, investor or fund profile from its PitchBook profile URL, including description, quick facts, website, headquarters, industries and verticals, funding rounds, investors, investments and acquisitions, exits, competitors, subsidiaries, patents, related news and FAQs.

- API page: [https://dataguru.cc/apis/pitchbook-profile-details/](https://dataguru.cc/apis/pitchbook-profile-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/profiles/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/pitchbook-profile-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/pitchbook-profile-details)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "pitchbook-profile-details",
            profile_url="https://pitchbook.com/profiles/company/54782-29",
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
| `profile_url` | string | yes | Full PitchBook profile URL (e.g. https://pitchbook.com/profiles/company/54782-29). |

## PitchBook Profile Search API

Search PitchBook by company, investor or firm name and get matching profiles with their type, PitchBook ID, profile URL and logo.

- API page: [https://dataguru.cc/apis/pitchbook-profile-search/](https://dataguru.cc/apis/pitchbook-profile-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/profiles/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/jobs-b2b/pitchbook-profile-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/pitchbook-profile-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "pitchbook-profile-search",
            query="stripe",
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
| `limit` | integer | no | Maximum number of profiles to return from the page (1-15). Default: `15`. |
| `page` | integer | no | Results page to return (15 profiles per page). Default: `1`. |
| `query` | string | yes | Company, investor or firm name, e.g. "stripe" |

## Upwork Freelancer Details API

Get an Upwork freelancer's public profile from its URL, including title, overview, hourly rate, Job Success Score, rating, hours and jobs worked, skills, agencies, portfolio and recent work history with client feedback.

- API page: [https://dataguru.cc/apis/upwork-freelancer-details/](https://dataguru.cc/apis/upwork-freelancer-details/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/upwork/freelancers/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Example: [examples/jobs-b2b/upwork-freelancer-details](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/upwork-freelancer-details)

```python
# See the linked example: it runs a search first to find a URL.
```

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full Upwork freelancer profile URL (e.g. https://www.upwork.com/freelancers/~017036bdae73929f68). |

## Upwork Freelancer Search API

Search Upwork freelancers by skill or keyword and get matching talent with names, titles, hourly rates, Job Success Scores, badges, earnings, locations, skills and profile links.

- API page: [https://dataguru.cc/apis/upwork-freelancer-search/](https://dataguru.cc/apis/upwork-freelancer-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/upwork/freelancers/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/jobs-b2b/upwork-freelancer-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/upwork-freelancer-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "upwork-freelancer-search",
            query="react developer",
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
| `limit` | integer | no | Maximum number of freelancers to return (up to 50). Default: `10`. |
| `query` | string | yes | Skill, job title or keywords, e.g. "react developer" |

## ZoomInfo Company Search API

Search ZoomInfo by company name or keyword and get the top matching companies with their ZoomInfo IDs, profile URLs, websites, logos and headquarters, plus the top matching people with job titles and employers.

- API page: [https://dataguru.cc/apis/zoominfo-company-search/](https://dataguru.cc/apis/zoominfo-company-search/)
- Endpoint: `POST https://api.dataguru.cc/api/v1/zoominfo/companies/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Example: [examples/jobs-b2b/zoominfo-company-search](https://github.com/dataguru-cc/dataguru-python/tree/main/examples/jobs-b2b/zoominfo-company-search)

```python
import json
import sys

from dataguru import DataGuru, DataGuruError


def main():
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        data = dg.call(
            "zoominfo-company-search",
            query="stripe",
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
| `query` | string | yes | Company name or keywords, e.g. "stripe" |
