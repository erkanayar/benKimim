from django.template.loader import render_to_string
from django.test import SimpleTestCase, TestCase
from django.urls import reverse


class PageTests(TestCase):
    def test_about(self):
        response = self.client.get(reverse("pages:about"))
        self.assertContains(response, "<title>Hakkımızda – benkimim?</title>", html=False)
        self.assertContains(response, "<h1", count=1)
        self.assertIn("public", response["Cache-Control"])

    def test_public_pages_answer_head_and_reject_post(self):
        # Link previews and monitors use HEAD; require_safe allows GET and HEAD only.
        for url in ("/", reverse("catalog:quiz_list"), reverse("pages:about"), "/robots.txt"):
            with self.subTest(url=url):
                self.assertEqual(self.client.head(url).status_code, 200)
                self.assertEqual(self.client.post(url).status_code, 405)

    def test_404_uses_site_layout_and_default_meta(self):
        response = self.client.get("/olmayan-sayfa/")
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "Bu sayfayı bulamadık", status_code=404)
        self.assertContains(
            response, 'href="http://localhost:8000/olmayan-sayfa/"', status_code=404
        )


class ErrorTemplateTests(SimpleTestCase):
    def test_500_renders_without_request_context(self):
        html = render_to_string("500.html")
        self.assertIn("Bir şeyler ters gitti", html)
        self.assertIn('content="noindex"', html)
