from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from apps.pages.legal import parse_body
from apps.pages.models import LegalPage

URLS = {
    "privacy": "/gizlilik-politikasi/",
    "kvkk": "/kvkk-aydinlatma-metni/",
    "terms": "/kullanim-kosullari/",
    "cookies": "/cerez-politikasi/",
    "contact": "/iletisim/",
}


class LegalPageTests(TestCase):
    def test_every_page_is_created_by_migration_and_served(self):
        self.assertEqual(LegalPage.objects.count(), 5)
        for kind, url in URLS.items():
            with self.subTest(kind=kind):
                page = LegalPage.objects.get(kind=kind)
                self.assertEqual(page.get_absolute_url(), url)
                res = self.client.get(url)
                self.assertContains(res, f"<title>{page.title} – benkimim?</title>", html=False)
                self.assertContains(res, "<h1", count=1)
                self.assertContains(res, "Son güncelleme: 7 Aralık 2026")
                if kind != "cookies":  # every other page names the contact address
                    self.assertContains(res, 'href="mailto:support.erasoft@gmail.com"')
                self.assertIn("public", res["Cache-Control"])
                self.assertNotIn("Set-Cookie", res.headers)
                self.assertEqual(self.client.post(url).status_code, 405)

    def test_drafts_match_real_data_flows(self):
        privacy = LegalPage.objects.get(kind="privacy").body
        for fact in ("30 gün", "14 gün", "90 gün", "HMAC", "OpenAI", "Frankfurt", "localStorage"):
            self.assertIn(fact, privacy)
        cookies = LegalPage.objects.get(kind="cookies").body
        self.assertIn("csrftoken", cookies)
        self.assertIn("sessionid", cookies)

    def test_drafts_cover_membership(self):
        # Must match apps/accounts: retention, deletion, e-mail processor, age statement.
        pages = {page.kind: page.body for page in LegalPage.objects.all()}
        for fact in ("7 gün", "Gmail", "13 yaşından büyü", "Hesabım", "Pazarlama e-postası"):
            self.assertIn(fact, pages["privacy"])
        for fact in ("Gmail", "kullanıcı adı", "hesap silinene kadar"):
            self.assertIn(fact, pages["kvkk"])
        self.assertIn("## Üyelik", pages["terms"])
        self.assertIn("giriş yaptığında", pages["cookies"])

    def test_membership_migration_keeps_pages_edited_in_admin(self):
        from importlib import import_module

        from django.apps import apps

        migration = import_module("apps.pages.migrations.0003_membership_legal_texts")
        LegalPage.objects.filter(kind="terms").update(body="Admin'de düzenlendi.")
        migration.update(apps, None)
        self.assertEqual(LegalPage.objects.get(kind="terms").body, "Admin'de düzenlendi.")

    def test_closed_notice_migration_replaces_only_the_previous_draft(self):
        from importlib import import_module

        from django.apps import apps

        migration = import_module("apps.pages.migrations.0005_membership_closed_notice")
        notice = (
            "- Üyelik şu anda yeni kayıtlara kapalıdır. Üyelikle ilgili hükümler, "
            "üyelik yeniden açıldığında ve yalnızca üye olanlar için uygulanır.\n"
        )
        terms = LegalPage.objects.get(kind="terms").body
        self.assertIn(notice, terms)
        old = terms.replace(notice, "")
        self.assertEqual(migration._sha(old), migration.PREVIOUS["terms"])
        LegalPage.objects.filter(kind="terms").update(body=old)
        LegalPage.objects.filter(kind="privacy").update(body="Admin'de düzenlendi.")
        migration.update(apps, None)
        self.assertEqual(LegalPage.objects.get(kind="terms").body, terms)
        self.assertEqual(LegalPage.objects.get(kind="privacy").body, "Admin'de düzenlendi.")

    def test_gmail_migration_replaces_only_the_brevo_draft(self):
        from importlib import import_module

        from django.apps import apps

        migration = import_module("apps.pages.migrations.0004_gmail_email_provider")
        privacy = LegalPage.objects.get(kind="privacy").body
        notice = (
            " Üyelik şu anda yeni kayıtlara kapalıdır. Üyelikle ilgili hükümler, "
            "üyelik yeniden açıldığında ve yalnızca üye olanlar için uygulanır."
        )
        brevo = privacy.replace(notice, "").replace(
            "Google LLC (Gmail; ABD;", "Brevo (Sendinblue SAS, Fransa;"
        )
        self.assertEqual(migration._sha(brevo), migration.PREVIOUS["privacy"])
        LegalPage.objects.filter(kind="privacy").update(body=brevo)
        LegalPage.objects.filter(kind="kvkk").update(body="Admin'de düzenlendi.")
        migration.update(apps, None)
        self.assertEqual(LegalPage.objects.get(kind="privacy").body, privacy)
        self.assertEqual(LegalPage.objects.get(kind="kvkk").body, "Admin'de düzenlendi.")

    def test_body_is_escaped_never_trusted_as_html(self):
        LegalPage.objects.filter(kind="terms").update(
            body="## <b>Başlık</b>\n\n<script>alert(1)</script>\n\n- <img src=x onerror=alert(1)>"
        )
        res = self.client.get(URLS["terms"])
        self.assertNotContains(res, "<script>alert(1)</script>")
        self.assertNotContains(res, "<img src=x")
        self.assertContains(res, "&lt;script&gt;alert(1)&lt;/script&gt;")
        self.assertContains(res, "&lt;b&gt;Başlık&lt;/b&gt;")

    def test_missing_page_is_404(self):
        LegalPage.objects.filter(kind="contact").delete()
        self.assertEqual(self.client.get(URLS["contact"]).status_code, 404)

    def test_footer_links_to_every_legal_page(self):
        res = self.client.get("/")
        for url in URLS.values():
            self.assertContains(res, f'href="{url}"')

    def test_sitemap_lists_legal_pages(self):
        res = self.client.get("/sitemap.xml")
        for url in URLS.values():
            self.assertContains(res, f"<loc>http://localhost:8000{url}</loc>")

    def test_admin_can_edit_but_not_add_or_delete(self):
        admin = get_user_model().objects.create_superuser("admin", "a@example.com", "pw-12345!")
        self.client.force_login(admin)
        page = LegalPage.objects.get(kind="cookies")
        self.assertEqual(self.client.get(reverse("admin:pages_legalpage_add")).status_code, 403)
        delete = reverse("admin:pages_legalpage_delete", args=[page.pk])
        self.assertEqual(self.client.get(delete).status_code, 403)
        change = reverse("admin:pages_legalpage_change", args=[page.pk])
        res = self.client.post(
            change,
            {
                "title": "Çerezler",
                "description": "Kısa açıklama",
                "last_updated": "2027-01-02",
                "body": "Yeni metin.",
            },
        )
        self.assertEqual(res.status_code, 302)
        page.refresh_from_db()
        self.assertEqual((page.title, page.kind, page.body), ("Çerezler", "cookies", "Yeni metin."))


class ParseBodyTests(SimpleTestCase):
    def test_headings_paragraphs_and_lists(self):
        blocks = parse_body(
            "Giriş satırı\ndevamı.\n\n## Başlık\n- bir\n  uzun madde\n- iki\nSonraki paragraf.\r\n"
        )
        self.assertEqual(
            [(b.kind, b.text, b.items) for b in blocks],
            [
                ("paragraph", "Giriş satırı devamı.", []),
                ("heading", "Başlık", []),
                ("list", "", ["bir uzun madde", "iki"]),
                ("paragraph", "Sonraki paragraf.", []),
            ],
        )

    def test_empty_body(self):
        self.assertEqual(parse_body("\n\n"), [])
