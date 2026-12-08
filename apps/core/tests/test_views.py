from django.test import TestCase
from django.urls import reverse


class HomeViewTests(TestCase):
    def test_home_renders_brand(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Kendini keşfetmenin en eğlenceli yolu.")
        self.assertContains(response, '<html lang="tr">', html=False)

    def test_self_hosted_font_is_preloaded(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertContains(
            response,
            '<link rel="preload" href="/static/fonts/bricolage-latin-tr.woff2" as="font" '
            'type="font/woff2" crossorigin>',
            html=False,
        )
        self.assertNotContains(response, "fonts.googleapis.com")

    def test_security_headers(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertEqual(response["X-Frame-Options"], "DENY")
        self.assertEqual(response["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response["Referrer-Policy"], "strict-origin-when-cross-origin")
