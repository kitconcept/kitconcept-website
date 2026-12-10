"""Schema.org (JSON-LD) mappers for content types.

Each mapper is a multi-adapter ``(context, request) -> ISchemaOrgMapper``
returning a JSON serializable dict (or ``None`` if the content type has no
schema.org representation).
"""

from DateTime import DateTime
from datetime import date
from datetime import datetime
from kitconcept.website.interfaces import ISchemaOrgMapper
from plone import api
from plone.app.contenttypes.interfaces import IEvent
from plone.app.contenttypes.interfaces import INewsItem
from plone.event.interfaces import IEventAccessor
from zope.component import adapter
from zope.interface import Interface
from zope.interface import implementer


SCHEMA_ORG = "https://schema.org"


def _iso(value) -> str | None:
    """Return an ISO 8601 representation of a DateTime/datetime/date."""
    if not value:
        return None
    if isinstance(value, DateTime):
        return value.ISO8601()
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return None


def _clean(data: dict) -> dict:
    """Drop empty values, schema.org consumers prefer missing over empty."""
    return {key: value for key, value in data.items() if value not in (None, "", [])}


@implementer(ISchemaOrgMapper)
@adapter(Interface, Interface)
class BaseMapper:
    """Fallback mapper for content types without a schema.org mapping."""

    def __init__(self, context, request):
        self.context = context
        self.request = request

    def __call__(self) -> dict | None:
        return None

    @property
    def url(self) -> str:
        return self.context.absolute_url()

    @property
    def language(self) -> str | None:
        language = getattr(self.context, "language", None)
        return language or None

    @property
    def keywords(self) -> list[str]:
        return list(getattr(self.context, "subject", None) or ())

    @property
    def image(self) -> str | None:
        """URL of the preview image, falling back to the content's own image."""
        relation = getattr(self.context, "preview_image_link", None)
        target = getattr(relation, "to_object", None) if relation else None
        if target is not None and getattr(target, "image", None):
            return f"{target.absolute_url()}/@@images/image"
        if getattr(self.context, "image", None):
            return f"{self.url}/@@images/image"
        return None

    @property
    def publisher(self) -> dict:
        portal = api.portal.get()
        return {
            "@type": "Organization",
            "name": portal.Title(),
            "url": portal.absolute_url(),
        }


@adapter(INewsItem, Interface)
class NewsArticleMapper(BaseMapper):
    """Map a News Item to https://schema.org/NewsArticle."""

    def __call__(self) -> dict:
        context = self.context
        authors = [
            {"@type": "Person", "name": creator} for creator in context.creators or ()
        ]
        return _clean({
            "@context": SCHEMA_ORG,
            "@type": "NewsArticle",
            "@id": self.url,
            "url": self.url,
            "mainEntityOfPage": {"@type": "WebPage", "@id": self.url},
            "headline": context.title,
            "description": context.description,
            "image": self.image,
            "datePublished": _iso(context.effective_date or context.created()),
            "dateModified": _iso(context.modified()),
            "author": authors,
            "publisher": self.publisher,
            "inLanguage": self.language,
            "keywords": self.keywords,
        })


@adapter(IEvent, Interface)
class EventMapper(BaseMapper):
    """Map an Event to https://schema.org/Event."""

    def _date(self, value: datetime | None, whole_day: bool) -> str | None:
        # schema.org recommends plain dates for whole day events
        if value is None:
            return None
        return _iso(value.date() if whole_day else value)

    def _location(self, accessor) -> dict | None:
        if accessor.location:
            return {
                "@type": "Place",
                "name": accessor.location,
                "address": accessor.location,
            }
        if accessor.event_url:
            return {"@type": "VirtualLocation", "url": accessor.event_url}
        return None

    def _attendance_mode(self, location: dict | None) -> str | None:
        # Google assumes offline events unless told otherwise, and then only
        # accepts a Place as location.
        match (location or {}).get("@type"):
            case "Place":
                return f"{SCHEMA_ORG}/OfflineEventAttendanceMode"
            case "VirtualLocation":
                return f"{SCHEMA_ORG}/OnlineEventAttendanceMode"
        return None

    def _organizer(self, accessor) -> dict | None:
        if not accessor.contact_name:
            return None
        return _clean({
            "@type": "Person",
            "name": accessor.contact_name,
            "email": accessor.contact_email,
            "telephone": accessor.contact_phone,
        })

    def __call__(self) -> dict:
        context = self.context
        accessor = IEventAccessor(context)
        whole_day = bool(accessor.whole_day)
        attendees = [
            {"@type": "Person", "name": name} for name in accessor.attendees or ()
        ]
        location = self._location(accessor)
        return _clean({
            "@context": SCHEMA_ORG,
            "@type": "Event",
            "@id": self.url,
            "url": self.url,
            "name": context.title,
            "description": context.description,
            "image": self.image,
            "startDate": self._date(accessor.start, whole_day),
            "endDate": self._date(accessor.end, whole_day),
            "eventStatus": "https://schema.org/EventScheduled",
            "eventAttendanceMode": self._attendance_mode(location),
            "location": location,
            "organizer": self._organizer(accessor),
            "attendee": attendees,
            "sameAs": accessor.event_url,
            "inLanguage": self.language,
            "keywords": self.keywords,
        })
