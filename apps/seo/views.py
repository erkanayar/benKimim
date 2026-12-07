from django.conf import settings
from django.http import HttpResponse
from django.urls import reverse
from django.views.decorators.cache import cache_control
from django.views.decorators.http import require_safe

from .meta import absolute_url


@require_safe
@cache_control(public=True, max_age=3600)
def robots_txt(request):
    """robots.txt (docs/SEO.md §6). The admin path is never listed."""
    if settings.SEO_NOINDEX:
        lines = ["User-agent: *", "Disallow: /"]
    else:
        lines = [
            "User-agent: *",
            f"Disallow: {reverse('catalog:search')}",
            "Disallow: /sonuc/",
            "Disallow: /api/",
            "Disallow: /internal/",
            "Disallow: /hesap/",
            "",
            f"Sitemap: {absolute_url(reverse('seo:sitemap'))}",
        ]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain; charset=utf-8")
