from plone import api
from plone.dexterity.fti import DexterityFTI

import pytest
import transaction


class TestContentTypeFTI:
    portal_type: str = "rss_feed"

    @pytest.fixture(autouse=True)
    def _setup(self, portal, get_fti):
        self.portal = portal
        self.fti: DexterityFTI = get_fti(self.portal_type)

    @pytest.mark.parametrize(
        "attr,expected",
        [
            ("title", "RSS Feed"),
            ("klass", "rss_provider.content.rss_feed.RSSFeed"),
            ("schema", "rss_provider.content.rss_feed.IRSSFeed"),
            ("global_allow", True),
            ("add_permission", "cmf.AddPortalContent"),
        ],
    )
    def test_fti(self, attr: str, expected):
        """Test FTI values."""
        fti = self.fti

        assert isinstance(fti, DexterityFTI)
        assert getattr(fti, attr) == expected

    @pytest.mark.parametrize(
        "behavior",
        [
            "volto.blocks",
            "plone.dublincore",
            "plone.namefromtitle",
            "plone.shortname",
            "plone.excludefromnavigation",
        ],
    )
    def test_behaviors(self, behavior: str):
        """The feed needs blocks (for its listing) and Dublin Core metadata."""
        assert behavior in self.fti.behaviors


class TestContentTypeCreate:
    @pytest.fixture(autouse=True)
    def _setup(self, portal):
        self.portal = portal

    def test_create(self):
        with api.env.adopt_roles(["Manager"]):
            feed = api.content.create(
                container=self.portal, type="rss_feed", title="Feed"
            )
        assert feed.portal_type == "rss_feed"
        assert feed.title == "Feed"

    @pytest.mark.parametrize(
        "field,expected",
        [
            ("max_title_length", 150),
            ("max_description_length", 400),
        ],
    )
    def test_defaults(self, field: str, expected: int):
        with api.env.adopt_roles(["Manager"]):
            feed = api.content.create(
                container=self.portal, type="rss_feed", title="Feed"
            )
        assert getattr(feed, field) == expected


class TestContentTypeRestAPI:
    """The frontend middleware builds the feed from the content's JSON."""

    @pytest.fixture(autouse=True)
    def _setup(self, functional_portal, anon_request):
        with api.env.adopt_roles(["Manager"]):
            feed = api.content.create(
                container=functional_portal,
                type="rss_feed",
                id="feed",
                title="Feed",
                description="Feed description",
                subject=["plone", "rss"],
                max_title_length=20,
                max_description_length=50,
            )
            api.content.transition(obj=feed, transition="publish")
        transaction.commit()
        resp = anon_request.get("/feed")
        assert resp.status_code == 200
        self.data = resp.json()

    @pytest.mark.parametrize(
        "key,expected",
        [
            ("@type", "rss_feed"),
            ("title", "Feed"),
            ("description", "Feed description"),
            ("max_title_length", 20),
            ("max_description_length", 50),
        ],
    )
    def test_fields(self, key: str, expected):
        assert self.data[key] == expected

    def test_subjects(self):
        """The feed's tags become the categories of the feed."""
        assert sorted(self.data["subjects"]) == ["plone", "rss"]
