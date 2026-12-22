from kitconcept.website.interfaces import IBrowserLayer
from plone.app.multilingual.interfaces import IPloneAppMultilingualInstalled
from plone.app.multilingual.interfaces import ITranslatable
from plone.restapi.interfaces import IExpandableElement
from plone.restapi.services.multilingual import pam
from zope.component import adapter
from zope.interface import implementer


@implementer(IExpandableElement)
@adapter(ITranslatable, IBrowserLayer)
class Translations(pam.Translations):
    """Do not look for translations if the site is not multilingual.

    Without plone.app.multilingual there is no `TranslationGroup` index, and the
    lookup of plone.restapi fails inside of a navigation root, like a Subsite.
    Volto requests this expander on every site since version 19.9.0.
    """

    def __call__(self, expand=False):
        installed = IPloneAppMultilingualInstalled.providedBy(self.request)
        return super().__call__(expand=expand and installed)
