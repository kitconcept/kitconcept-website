from kitconcept.website import PACKAGE_NAME
from Products.GenericSetup.upgrade import listUpgradeSteps

import pytest


class TestUpgradeRssProvider:
    profile_id: str = f"{PACKAGE_NAME}:default"
    source: str = "20261030001"
    destination: str = "20261215001"

    @pytest.fixture(autouse=True)
    def _setup(self, portal, setup_tool):
        self.portal = portal
        self.setup_tool = setup_tool

    def test_profile_version(self, profile_last_version):
        assert profile_last_version(self.profile_id) == self.destination

    def test_upgrade_step_registered(self):
        steps = listUpgradeSteps(self.setup_tool, self.profile_id, self.source)
        destinations = {
            ".".join(step["dest"])
            for step in (s if isinstance(s, dict) else s[0] for s in steps)
        }
        assert self.destination in destinations

    def test_upgrade_installs_rss_feed(self, get_fti):
        """Running the upgrade step (re)installs the rss_feed type."""
        types_tool = self.portal.portal_types
        types_tool.manage_delObjects(["rss_feed"])
        assert "rss_feed" not in types_tool.objectIds()

        self.setup_tool.setLastVersionForProfile(self.profile_id, self.source)
        self.setup_tool.upgradeProfile(self.profile_id, dest=self.destination)

        assert get_fti("rss_feed").title == "RSS Feed"
        assert self.setup_tool.getLastVersionForProfile(self.profile_id) == (
            self.destination,
        )
