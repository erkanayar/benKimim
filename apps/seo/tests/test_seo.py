from django.conf import settings
from django.core.cache import cache
from django.template import Context, Template
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.catalog.models import Quiz
from apps.quizzes.tests.factories import make_category, make_quiz
from apps.seo.meta import build_meta


@override_settings(SITE_URL="https://benkimim.example")
class RobotsAndSitemapTests(TestCase):
    def setUp(self):
        cache.clear()
        category = make_category(name="Kişilik")
        self.live = make_quiz(
            category,
            title="Yayındaki test",
            status=Quiz.Status.PUBLISHED,
            published_at=timezone.now(),
        )
        self.draft = make_quiz(category, title="Taslak test")
        make_category(name="Boş kategori")

    def test_robots_txt(self):
        response = self.client.get("/robots.txt")
        self.assertEqual(response["Content-Type"], "text/plain; charset=utf-8")
        body = response.content.decode()
        self.assertIn("Disallow: /ara/", body)
        self.assertIn("Sitemap: https://benkimim.example/sitemap.xml", body)
        self.assertNotIn(settings.ADMIN_URL.strip("/"), body)

    @override_settings(SEO_NOINDEX=True)
    def test_noindex_mode_blocks_everything(self):
        self.assertEqual(
            self.client.get("/robots.txt").content.decode(), "User-agent: *\nDisallow: /\n"
        )
        response = self.client.get(reverse("catalog:home"))
        self.assertContains(response, '<meta name="robots" content="noindex, follow">')

    def test_no_site_verification_tag_by_default(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertNotContains(response, "google-site-verification")

    @override_settings(GOOGLE_SITE_VERIFICATION='abc123"<x>')
    def test_site_verification_tag_on_home_page_only(self):
        home = self.client.get(reverse("catalog:home"))
        self.assertContains(
            home, '<meta name="google-site-verification" content="abc123&quot;&lt;x&gt;">'
        )
        self.assertNotContains(self.client.get(reverse("pages:about")), "google-site-verification")

    def test_sitemap_lists_only_public_urls(self):
        body = self.client.get(reverse("seo:sitemap")).content.decode()
        self.assertIn("<loc>https://benkimim.example/</loc>", body)
        self.assertIn(f"<loc>https://benkimim.example{self.live.get_absolute_url()}</loc>", body)
        self.assertIn("<loc>https://benkimim.example/kategori/kisilik/</loc>", body)
        self.assertIn("<loc>https://benkimim.example/hakkimizda/</loc>", body)
        self.assertNotIn(self.draft.slug, body)
        self.assertNotIn("bos-kategori", body)  # no published quiz in it
        self.assertNotIn("/ara/", body)


class MetaTests(SimpleTestCase):
    def test_description_is_shortened(self):
        meta = build_meta(title="Uzun", description="kelime " * 60, path="/x/")
        self.assertLessEqual(len(meta.description), 155)
        self.assertTrue(meta.description.endswith("…"))

    def test_jsonld_filter_cannot_close_the_script(self):
        html = Template("{% load seo_tags %}{{ data|jsonld }}").render(
            Context({"data": {"name": "</script><script>alert(1)</script>"}})
        )
        self.assertTrue(html.startswith('<script type="application/ld+json">'))
        self.assertEqual(html.count("</script>"), 1)
        self.assertIn("\u003c/script\u003e", html)
