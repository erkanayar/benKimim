from urllib.parse import urlsplit

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.catalog import services


class SiteUrlSitemap(Sitemap):
    """Absolute URLs from SITE_URL (no sites framework; host header is not trusted here)."""

    def get_domain(self, site=None):
        return urlsplit(settings.SITE_URL).netloc

    def get_urls(self, page=1, site=None, protocol=None):
        # The request scheme may be "http" behind the proxy; SITE_URL is authoritative.
        return super().get_urls(page, site, urlsplit(settings.SITE_URL).scheme)


class StaticSitemap(SiteUrlSitemap):
    changefreq = "weekly"

    def items(self):
        return [
            "catalog:home",
            "catalog:quiz_list",
            "pages:about",
            "pages:privacy",
            "pages:kvkk",
            "pages:terms",
            "pages:cookies",
            "pages:contact",
        ]

    def location(self, item):
        return reverse(item)


class CategorySitemap(SiteUrlSitemap):
    changefreq = "weekly"

    def items(self):
        return services.visible_categories()

    def lastmod(self, item):
        return item.updated_at


class QuizSitemap(SiteUrlSitemap):
    changefreq = "monthly"

    def items(self):
        return services.published_quizzes().order_by("-published_at")

    def lastmod(self, item):
        return item.updated_at


SITEMAPS = {"static": StaticSitemap, "categories": CategorySitemap, "quizzes": QuizSitemap}
