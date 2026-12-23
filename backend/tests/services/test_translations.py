from plone import api
from plone.restapi.services.multilingual import pam

import pytest
import transaction


@pytest.fixture
def contents(functional_portal):
    with api.env.adopt_roles(["Manager"]):
        subsite = api.content.create(
            container=functional_portal, type="Subsite", id="a-subsite", title="Subsite"
        )
        page = api.content.create(
            container=subsite, type="Document", id="a-page", title="A Page"
        )
        for obj in (subsite, page):
            api.content.transition(obj=obj, transition="publish")
    transaction.commit()


class TestTranslationsNotMultilingual:
    """Volto expands the translations also on sites that are not multilingual."""

    @pytest.mark.parametrize("path", ["/a-subsite", "/a-subsite/a-page"])
    def test_expand(self, contents, anon_request, path):
        resp = anon_request.get(f"{path}?expand=translations")
        assert resp.status_code == 200
        translations = resp.json()["@components"]["translations"]
        assert list(translations) == ["@id"]

    def test_override_is_still_needed(self, contents, functional_portal):
        """Fails once plone.restapi has the fix: then remove our override.

        See the TODO in `kitconcept.website.services.translations`.
        """
        subsite = functional_portal["a-subsite"]
        expander = pam.Translations(subsite, functional_portal.REQUEST)
        # Without the fix, unrelated content is returned as translations
        assert "items" in expander(expand=True)["translations"]
