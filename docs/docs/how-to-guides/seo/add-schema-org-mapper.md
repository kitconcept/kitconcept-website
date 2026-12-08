---
myst:
  html_meta:
    description: "Add a schema.org JSON-LD mapper for a custom content type, so search engines can show it as a rich result."
    keywords: "schema.org, JSON-LD, structured data, rich results, SEO, mapper, adapter, content type"
doc_type: how-to
audience: developer
tags: [seo, structured-data, backend]
---

# Add a schema.org mapper for a custom content type

This guide shows you how to output [schema.org](https://schema.org/) structured data (JSON-LD) for a custom content type, so search engines such as Google can understand it and show it as a [rich result](https://developers.google.com/search/docs/appearance/structured-data/search-gallery).

As an example, it maps a custom **Job Posting** content type to [`schema.org/JobPosting`](https://schema.org/JobPosting).

## How it works

You only need to write the mapper. The rest is already in place:

- **Backend:** each content type is mapped by a *mapper*, a multi-adapter for `(context, request)` that provides `kitconcept.website.interfaces.ISchemaOrgMapper`. It returns a JSON-serializable `dict`, or `None` if the type has no schema.org representation.
- **Fallback:** `BaseMapper` is registered for every object (`Interface`) and returns `None`. A mapper registered for a more specific interface, such as `INewsItem`, overrides it for that type.
- **REST API:** the `@jsonld` endpoint and the `jsonld` expander call the mapper for the current object. The result is in the `items` key.
- **Frontend:** `@kitconcept/website` requests the `jsonld` expander with every content request and renders `items` into a `<script type="application/ld+json">` tag in the page.

The existing mappers are in [`backend/src/kitconcept/website/mapper.py`](https://github.com/kitconcept/kitconcept-website/blob/main/backend/src/kitconcept/website/mapper.py):

| Content type | Mapper              | schema.org type                                          |
| ------------ | ------------------- | -------------------------------------------------------- |
| News Item    | `NewsArticleMapper` | [`NewsArticle`](https://schema.org/NewsArticle)          |
| Event        | `EventMapper`       | [`Event`](https://schema.org/Event)                      |
| Anything else| `BaseMapper`        | none (`items` is `null`)                                 |

## Prerequisites

- A working backend development setup (`make -C backend install`).
- A Dexterity content type that provides its own interface. The mapper is looked up by interface, not by portal type name. The example below assumes a `Job Posting` type with this schema:

  ```python
  # backend/src/foo/bar/content/job_posting.py
  from plone.dexterity.content import Item
  from plone.supermodel.model import Schema
  from zope import schema
  from zope.interface import implementer


  class IJobPosting(Schema):
      """Job Posting content type interface"""

      valid_through = schema.Datetime(title="Valid through", required=False)
      employment_type = schema.Choice(
          title="Employment type",
          values=["FULL_TIME", "PART_TIME", "CONTRACTOR", "INTERN"],
          required=False,
      )
      street_address = schema.TextLine(title="Street address", required=False)
      postal_code = schema.TextLine(title="Postal code", required=False)
      city = schema.TextLine(title="City", required=False)
      country = schema.TextLine(title="Country code", default="DE")


  @implementer(IJobPosting)
  class JobPosting(Item):
      """Job Posting content type"""
  ```

  Replace the interface and field names in the following steps with the ones of your type.

## Steps

### 1. Pick the schema.org type and its properties

1. Find the matching type on [schema.org](https://schema.org/docs/full.html). For the example, it's [`JobPosting`](https://schema.org/JobPosting).
2. If you want a Google rich result, check whether Google supports the type in the [Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery). If it does, open its feature guide, for example [Job posting structured data](https://developers.google.com/search/docs/appearance/structured-data/job-posting). Google lists **required** and **recommended** properties there. Google only shows the rich result when all required properties are present.
3. Map each property to a field of your content type. For `JobPosting`:

   | schema.org property                                                 | Source                                    | Google      |
   | ------------------------------------------------------------------- | ----------------------------------------- | ----------- |
   | [`title`](https://schema.org/title)                                 | `context.title`                           | required    |
   | [`description`](https://schema.org/description)                     | `context.description`                     | required    |
   | [`datePosted`](https://schema.org/datePosted)                       | publishing date, falling back to creation | required    |
   | [`hiringOrganization`](https://schema.org/hiringOrganization)       | the site, from `BaseMapper.publisher`     | required    |
   | [`jobLocation`](https://schema.org/jobLocation)                     | address fields, as a `Place`              | required    |
   | [`validThrough`](https://schema.org/validThrough)                   | `valid_through`                           | recommended |
   | [`employmentType`](https://schema.org/employmentType)               | `employment_type`                         | recommended |

### 2. Write the mapper

Add a mapper class to `backend/src/kitconcept/website/mapper.py`. Subclass `BaseMapper` to reuse its helpers:

- `self.url`: the absolute URL of the object.
- `self.language`: the object's language, or `None`.
- `self.keywords`: the object's tags as a list.
- `self.image`: URL of the preview image or lead image, or `None`.
- `self.publisher`: the site as an `Organization`.

Use the module's helpers for the values:

- `_iso(value)` converts `DateTime`, `datetime`, and `date` values to ISO 8601.
- `_clean(data)` drops keys whose value is `None`, `""`, or `[]`. Search engines prefer missing properties over empty ones.

```python
from foo.bar.content.job_posting import IJobPosting
from kitconcept.website.mapper import _clean
from kitconcept.website.mapper import _iso
from kitconcept.website.mapper import BaseMapper
from kitconcept.website.mapper import SCHEMA_ORG
from zope.component import adapter
from zope.interface import Interface


@adapter(IJobPosting, Interface)
class JobPostingMapper(BaseMapper):
    """Map a Job Posting to https://schema.org/JobPosting."""

    def _location(self) -> dict | None:
        context = self.context
        address = _clean({
            "@type": "PostalAddress",
            "streetAddress": context.street_address,
            "postalCode": context.postal_code,
            "addressLocality": context.city,
            "addressCountry": context.country,
        })
        if len(address) == 1:  # only "@type" is left
            return None
        return {"@type": "Place", "address": address}

    def __call__(self) -> dict:
        context = self.context
        return _clean({
            "@context": SCHEMA_ORG,
            "@type": "JobPosting",
            "@id": self.url,
            "url": self.url,
            "title": context.title,
            "description": context.description,
            "image": self.image,
            "datePosted": _iso(context.effective_date or context.created()),
            "validThrough": _iso(context.valid_through),
            "employmentType": context.employment_type,
            "hiringOrganization": self.publisher,
            "jobLocation": self._location(),
            "inLanguage": self.language,
        })
```

Keep these points in mind:

- Always set `@context` and `@type`. Set `@id` to the object URL so that other JSON-LD nodes can reference it.
- Wrap the result in `_clean()`, including nested objects. The `__call__` method must return something JSON-serializable: convert dates with `_iso()`, and never return persistent objects or `RelationValue`s.
- Use absolute URLs for `url`, `image`, and every other link.
- Return `None` from `__call__` if a specific object should not output structured data, for example a job posting that has expired.

### 3. Register the mapper

Register the adapter in your projects `configure.zcml`:

```xml
  <!-- Schema.org (JSON-LD) mappers -->
  <adapter factory=".mapper.JobPostingMapper" />
```

The `@adapter` decorator already declares what the mapper adapts, and `BaseMapper` declares what it provides, so `factory` is enough.

You don't need to change the frontend. It renders whatever the mapper returns.

### 4. Add tests

Add a test class to `backend/tests/services/test_jsonld.py`. Use the existing `anon_request` and `traverse` fixtures:

```python
class TestJsonLdJobPosting:
    @pytest.fixture(autouse=True)
    def _setup(self, functional_portal, anon_request):
        with api.env.adopt_roles(["Manager"]):
            job = api.content.create(
                container=functional_portal,
                type="Job Posting",
                id="a-job",
                title="Plone Developer",
                description="Join our team.",
                valid_through=datetime(2027, 1, 31, 23, 59, tzinfo=TZ),
                employment_type="FULL_TIME",
                city="Bonn",
            )
            api.content.transition(obj=job, transition="publish")
        transaction.commit()
        resp = anon_request.get("/a-job/@jsonld")
        assert resp.status_code == 200
        self.data = resp.json()["items"]

    @pytest.mark.parametrize(
        "path,expected",
        [
            ("@context", "https://schema.org"),
            ("@type", "JobPosting"),
            ("title", "Plone Developer"),
            ("employmentType", "FULL_TIME"),
            ("hiringOrganization/@type", "Organization"),
            ("jobLocation/address/addressLocality", "Bonn"),
            ("validThrough", "2027-01-31T23:59:00+01:00"),
        ],
    )
    def test_values(self, traverse, path, expected):
        assert traverse(self.data, path) == expected
```

Run the test:

```sh
make -C backend test
```

## Verification

1. Start the backend and create a published Job Posting.
2. Request the endpoint directly and check the `items` key:

   ```sh
   curl -s -H "Accept: application/json" http://localhost:8080/Plone/a-job/@jsonld
   ```

3. Start the frontend, open the job posting, and view the page source. Look for the `<script type="application/ld+json">` tag. Its content must match `items`.
4. Validate the markup:
   - [Google Rich Results Test](https://search.google.com/test/rich-results): checks whether Google can create a rich result from the page, and lists missing required and recommended properties.
   - [Schema Markup Validator](https://validator.schema.org/): checks the markup against the schema.org vocabulary, including types that Google has no rich result for.

   Both tools can only fetch public URLs. For a local site, switch to the **Code** tab and paste the page source or the JSON-LD from step 2.

## Reference

- [schema.org type hierarchy](https://schema.org/docs/full.html)
- [schema.org `JobPosting`](https://schema.org/JobPosting)
- [Google: Introduction to structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Google: Structured data Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)
- [Google: Job posting structured data](https://developers.google.com/search/docs/appearance/structured-data/job-posting)
- [Google: Structured data general guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Google Rich Results Test](https://search.google.com/test/rich-results)
- [Schema Markup Validator](https://validator.schema.org/)
