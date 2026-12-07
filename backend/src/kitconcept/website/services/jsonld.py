from kitconcept.website.interfaces import ISchemaOrgMapper
from plone.restapi.interfaces import IExpandableElement
from plone.restapi.services import Service
from zope.component import adapter
from zope.component import getMultiAdapter
from zope.interface import Interface
from zope.interface import implementer


@implementer(IExpandableElement)
@adapter(Interface, Interface)
class JsonLd:
    def __init__(self, context, request):
        self.context = context
        self.request = request

    def __call__(self, expand=False):
        result = {"jsonld": {"@id": f"{self.context.absolute_url()}/@jsonld"}}
        if expand:
            # Look up a per-type mapper adapter (e.g. INewsItem -> NewsArticle)
            result["jsonld"]["items"] = getMultiAdapter(
                (self.context, self.request), ISchemaOrgMapper
            )()
        return result


class JsonLdGet(Service):
    def reply(self):
        jsonld = JsonLd(self.context, self.request)
        return jsonld(expand=True)["jsonld"]
