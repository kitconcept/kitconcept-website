from datetime import datetime
from plone import api
from zoneinfo import ZoneInfo

import pytest
import transaction


TZ = ZoneInfo("Europe/Berlin")


@pytest.fixture
def contents(functional_portal):
    with api.env.adopt_roles(["Manager"]):
        news = api.content.create(
            container=functional_portal,
            type="News Item",
            id="a-news-item",
            title="A News Item",
            description="News description",
            subject=["plone", "seo"],
        )
        event = api.content.create(
            container=functional_portal,
            type="Event",
            id="an-event",
            title="An Event",
            description="Event description",
            start=datetime(2026, 12, 24, 18, 0, tzinfo=TZ),
            end=datetime(2026, 12, 24, 20, 0, tzinfo=TZ),
            location="Bonn",
            contact_name="Jane Doe",
            contact_email="jane@example.com",
            event_url="https://example.com/event",
        )
        document = api.content.create(
            container=functional_portal,
            type="Document",
            id="a-document",
            title="A Document",
        )
        for obj in (news, event, document):
            api.content.transition(obj=obj, transition="publish")
    transaction.commit()
    return {"news": news, "event": event, "document": document}


class TestJsonLdNewsItem:
    @pytest.fixture(autouse=True)
    def _setup(self, contents, anon_request):
        resp = anon_request.get("/a-news-item/@jsonld")
        assert resp.status_code == 200
        self.data = resp.json()["items"]
        self.url = contents["news"].absolute_url()

    @pytest.mark.parametrize(
        "path,expected",
        [
            ("@context", "https://schema.org"),
            ("@type", "NewsArticle"),
            ("headline", "A News Item"),
            ("description", "News description"),
            ("author/0/@type", "Person"),
            ("publisher/@type", "Organization"),
            ("publisher/name", "Site"),
            ("keywords", ["plone", "seo"]),
        ],
    )
    def test_values(self, traverse, path, expected):
        assert traverse(self.data, path) == expected

    def test_url(self):
        assert self.data["@id"] == self.url
        assert self.data["mainEntityOfPage"]["@id"] == self.url

    def test_dates(self):
        assert self.data["datePublished"]
        assert self.data["dateModified"]

    def test_no_image(self):
        assert "image" not in self.data


class TestJsonLdEvent:
    @pytest.fixture(autouse=True)
    def _setup(self, contents, anon_request):
        resp = anon_request.get("/an-event/@jsonld")
        assert resp.status_code == 200
        self.data = resp.json()["items"]

    @pytest.mark.parametrize(
        "path,expected",
        [
            ("@context", "https://schema.org"),
            ("@type", "Event"),
            ("name", "An Event"),
            ("description", "Event description"),
            ("startDate", "2026-12-24T18:00:00+01:00"),
            ("endDate", "2026-12-24T20:00:00+01:00"),
            ("location/@type", "Place"),
            ("location/name", "Bonn"),
            ("organizer/name", "Jane Doe"),
            ("organizer/email", "jane@example.com"),
            ("sameAs", "https://example.com/event"),
            ("eventStatus", "https://schema.org/EventScheduled"),
            ("eventAttendanceMode", "https://schema.org/OfflineEventAttendanceMode"),
        ],
    )
    def test_values(self, traverse, path, expected):
        assert traverse(self.data, path) == expected


class TestJsonLdOnlineEvent:
    @pytest.fixture(autouse=True)
    def _setup(self, functional_portal, anon_request):
        with api.env.adopt_roles(["Manager"]):
            event = api.content.create(
                container=functional_portal,
                type="Event",
                id="an-online-event",
                title="An Online Event",
                start=datetime(2026, 12, 24, 18, 0, tzinfo=TZ),
                end=datetime(2026, 12, 24, 20, 0, tzinfo=TZ),
                event_url="https://example.com/stream",
            )
            api.content.transition(obj=event, transition="publish")
        transaction.commit()
        resp = anon_request.get("/an-online-event/@jsonld")
        assert resp.status_code == 200
        self.data = resp.json()["items"]

    @pytest.mark.parametrize(
        "path,expected",
        [
            ("eventAttendanceMode", "https://schema.org/OnlineEventAttendanceMode"),
            ("location/@type", "VirtualLocation"),
            ("location/url", "https://example.com/stream"),
        ],
    )
    def test_values(self, traverse, path, expected):
        assert traverse(self.data, path) == expected


class TestJsonLdFallback:
    def test_document_has_no_items(self, contents, anon_request):
        resp = anon_request.get("/a-document/@jsonld")
        assert resp.status_code == 200
        assert resp.json()["items"] is None


class TestJsonLdExpander:
    def test_expand_on_content(self, contents, anon_request):
        resp = anon_request.get("/a-news-item?expand=jsonld")
        assert resp.status_code == 200
        jsonld = resp.json()["@components"]["jsonld"]
        assert jsonld["items"]["@type"] == "NewsArticle"

    def test_expand_on_site_root(self, contents, anon_request):
        resp = anon_request.get("/?expand=jsonld")
        assert resp.status_code == 200
        assert resp.json()["@components"]["jsonld"]["items"] is None
