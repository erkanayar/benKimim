"""Page metadata for templates/components/seo_meta.html (docs/SEO.md §3–5).

Views build one ``PageMeta`` and pass it as ``meta``; nothing else prints meta tags.
"""

from dataclasses import dataclass, field

from django.conf import settings
from django.templatetags.static import static
from django.urls import reverse
from django.utils.text import Truncator
from django.utils.translation import gettext as _

SITE_NAME = "benkimim?"
DESCRIPTION_MAX = 155


def site_slogan() -> str:
    return _("Kendini keşfetmenin en eğlenceli yolu.")


def absolute_url(path_or_url: str) -> str:
    """Absolute URL on SITE_URL for paths; full URLs (e.g. Supabase media) pass through."""
    if not path_or_url or path_or_url.startswith(("http://", "https://")):
        return path_or_url
    return settings.SITE_URL.rstrip("/") + "/" + path_or_url.lstrip("/")


def short_description(text: str) -> str:
    return Truncator(" ".join(str(text).split())).chars(DESCRIPTION_MAX)


@dataclass
class PageMeta:
    title: str
    description: str
    path: str
    noindex: bool = False
    image_url: str = ""
    image_alt: str = ""
    image_width: int | None = None
    image_height: int | None = None
    jsonld: list[dict] = field(default_factory=list)

    @property
    def canonical(self) -> str:
        return absolute_url(self.path)

    @property
    def robots(self) -> str:
        if self.noindex or settings.SEO_NOINDEX:
            return "noindex, follow"
        return "index, follow"


def build_meta(
    *,
    title: str | None,
    description: str = "",
    path: str,
    noindex: bool = False,
    image_url: str = "",
    image_alt: str = "",
    jsonld: list[dict] | None = None,
) -> PageMeta:
    """``title=None`` means the home page title; others get the " – benkimim?" suffix."""
    full_title = (
        f"{SITE_NAME} – {site_slogan().rstrip('.')}" if title is None else f"{title} – {SITE_NAME}"
    )
    meta = PageMeta(
        title=full_title,
        description=short_description(description or site_slogan()),
        path=path,
        noindex=noindex,
        jsonld=jsonld or [],
    )
    if image_url:
        meta.image_url, meta.image_alt = absolute_url(image_url), image_alt or full_title
    else:
        meta.image_url = absolute_url(static("img/og-default.png"))
        meta.image_alt = f"{SITE_NAME} – {site_slogan()}"
        meta.image_width, meta.image_height = 1200, 630
    return meta


def site_jsonld() -> list[dict]:
    home = absolute_url("/")
    search = absolute_url(reverse("catalog:search"))
    return [
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": SITE_NAME,
            "url": home,
            "inLanguage": "tr",
            "potentialAction": {
                "@type": "SearchAction",
                "target": {
                    "@type": "EntryPoint",
                    "urlTemplate": f"{search}?q={{search_term_string}}",
                },
                "query-input": "required name=search_term_string",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": SITE_NAME,
            "url": home,
            "logo": absolute_url(static("img/apple-touch-icon.png")),
        },
    ]


def breadcrumbs_jsonld(items: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name, "item": absolute_url(path)}
            for i, (name, path) in enumerate(items, start=1)
        ],
    }
