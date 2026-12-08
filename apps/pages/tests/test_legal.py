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
                day = "8" if kind == "cookies" else "9"
                self.assertContains(res, f"Son güncelleme: {day} Aralık 2026")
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
        for fact in ("7 gün", "Gmail", "13 yaşından büyü", "Hesap ayarları", "Pazarlama e-postası"):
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

    OPTIONAL = (
        "Üyelik tamamen isteğe bağlıdır: testleri çözmek, sonucunu görmek ve paylaşmak için "
        "üye olman ya da e-posta adresi vermen gerekmez. Üyelikle ilgili hükümler yalnızca "
        "üye olmayı seçenler için uygulanır."
    )
    CLOSED = (
        "Üyelik şu anda yeni kayıtlara kapalıdır. Üyelikle ilgili hükümler, "
        "üyelik yeniden açıldığında ve yalnızca üye olanlar için uygulanır."
    )

    def _run(self, name, kind, old, other):
        from importlib import import_module

        from django.apps import apps

        migration = import_module(f"apps.pages.migrations.{name}")
        current = LegalPage.objects.get(kind=kind).body
        self.assertEqual(migration._sha(old), migration.PREVIOUS[kind])
        LegalPage.objects.filter(kind=kind).update(body=old)
        LegalPage.objects.filter(kind=other).update(body="Admin'de düzenlendi.")
        migration.update(apps, None)
        self.assertEqual(LegalPage.objects.get(kind=kind).body, current)
        self.assertEqual(LegalPage.objects.get(kind=other).body, "Admin'de düzenlendi.")

    def test_every_text_says_membership_is_optional(self):
        for kind in ("privacy", "kvkk", "terms"):
            self.assertIn(self.OPTIONAL, LegalPage.objects.get(kind=kind).body)

    COMPARE = "- Arkadaşınla karşılaştırma: Sonuç sayfandaki davet bağlantısını paylaşırsan"

    def test_privacy_explains_friend_comparison(self):
        self.assertIn(self.COMPARE, LegalPage.objects.get(kind="privacy").body)

    FEEDBACK = '- "Bu sonuç sana uydu mu?" cevabın: Sonuç sayfasında bu soruyu cevaplarsan'

    def test_privacy_explains_result_feedback(self):
        self.assertIn(self.FEEDBACK, LegalPage.objects.get(kind="privacy").body)

    # pages.0009 (WebGuard): text after → text as of pages.0008, to rebuild older drafts.
    WEBGUARD_0009 = {
        "privacy": [
            (
                (
                    "- Giriş güvenliği: Hatalı giriş denemelerinde, hesabını korumak için "
                    "deneme yapılan kullanıcı adı, IP adresi, tarayıcı bilgisi (user "
                    "agent) ve istenen sayfa adresi kaydedilir. Parolan bu kayda yazılmaz. "
                    "Kayıt, bir saatlik kilit süresi dolduktan sonra her gün çalışan "
                    "otomatik temizlikte silinir."
                ),
                (
                    "- Giriş güvenliği: Hatalı giriş denemelerinde, hesabını korumak için "
                    "deneme yapılan kullanıcı adı ve IP adresi bir saat süreyle tutulur."
                ),
            ),
            (
                (
                    "- Hatalı giriş denemesi kayıtları: bir saatlik kilit süresi dolduktan "
                    "sonraki ilk günlük temizlikte (en geç yaklaşık bir gün içinde) "
                    "silinir."
                ),
                ("- Hatalı giriş denemesi kayıtları: 1 saat."),
            ),
        ],
        "kvkk": [
            (
                (
                    "- Test verileri: bir testte seçtiğin cevaplar, hesaplanan sonuç, "
                    'istersen sana özel hazırlanan yorum, sonuç sayfasında verdiğin "Bu '
                    'sonuç sana uydu mu?" cevabı ve bir arkadaşınla karşılaştırma '
                    "yaptıysan iki sonuç arasındaki bağ."
                ),
                (
                    "- Test verileri: bir testte seçtiğin cevaplar, hesaplanan sonuç ve "
                    "istersen sana özel hazırlanan yorum."
                ),
            ),
            (
                (
                    "hatalı giriş denemelerinde kullanıcı adı, IP adresi, tarayıcı bilgisi "
                    "ve istenen sayfa adresi."
                ),
                ("hatalı giriş denemelerinde kullanıcı adı ve IP adresi."),
            ),
            (
                (
                    "- İstediğinde sonucuna özel yorum hazırlamak.\n- Davet bağlantısıyla "
                    "karşılaştırma yaptığında ikinizin sonuç tipini ve benzerlik oranını "
                    "birbirinize göstermek (cevaplar ve kimlik bilgisi paylaşılmaz).\n- "
                    'Testleri iyileştirmek için her sonuç tipine kaç kez "uydu" ve '
                    '"uymadı" dendiğini kimseyle eşleştirilemeyen toplam sayılar olarak '
                    "izlemek."
                ),
                ("- İstediğinde sonucuna özel yorum hazırlamak."),
            ),
        ],
        "terms": [
            (
                (
                    "Bu koşullar, benkimim? sitesini kullanırken geçerli olan kuralları "
                    "anlatır. Üye olursan bu koşulları kayıt sırasında ayrıca kabul "
                    "edersin. Lütfen dikkatle oku."
                ),
                (
                    "benkimim? sitesini kullanarak aşağıdaki koşulları kabul etmiş "
                    "olursun. Lütfen dikkatle oku."
                ),
            ),
            (
                (
                    "Yürürlükteki hukukun izin verdiği ölçüde, test sonuçlarına veya yapay "
                    "zekâ yorumlarına dayanarak alınan kararlardan doğan zararlardan "
                    "sorumlu değiliz. Kast ve ağır ihmalden doğan sorumluluğumuz saklıdır."
                ),
                (
                    "Yürürlükteki hukukun izin verdiği ölçüde, test sonuçlarına veya yapay "
                    "zekâ yorumlarına dayanarak alınan kararlardan doğan zararlardan "
                    "sorumlu değiliz."
                ),
            ),
            (
                (
                    "Bu koşulları güncelleyebiliriz. Güncel metin ve son güncelleme tarihi "
                    "her zaman bu sayfadadır. Değişiklikler yayımlandıkları tarihten "
                    "sonraki kullanımlara uygulanır; geriye dönük uygulanmaz. Üyeysen ve "
                    'yeni koşulları kabul etmiyorsan hesabını "Hesabım" sayfasından '
                    "istediğin an silebilirsin."
                ),
                (
                    "Bu koşulları güncelleyebiliriz. Güncel metin ve son güncelleme tarihi "
                    "her zaman bu sayfadadır. Güncellemeden sonra siteyi kullanmaya devam "
                    "etmen, yeni koşulları kabul ettiğin anlamına gelir."
                ),
            ),
            (
                (
                    "Bu koşullara Türkiye Cumhuriyeti hukuku uygulanır. 6502 sayılı "
                    "Tüketicinin Korunması Hakkında Kanun'dan doğan hakların saklıdır."
                ),
                ("Bu koşullara Türkiye Cumhuriyeti hukuku uygulanır."),
            ),
        ],
    }

    # pages.0011 (no "Hesabım" page any more): text after → text as of pages.0010.
    ACCOUNT_0011 = {
        "contact": [('"Hesap ayarları" sayfasından kendin', '"Hesabım" sayfasından kendin')],
        "kvkk": [('"Hesap ayarları" sayfasından istediğin', '"Hesabım" sayfasından istediğin')],
        "privacy": [
            ('"Hesap ayarları" sayfasından istediğin', '"Hesabım" sayfasından istediğin'),
            (
                'sonuçlarını ve favorilerini "Sonuçlarım" ve "Favorilerim" sayfalarında '
                'görebilir; "Hesap ayarları" sayfasında e-posta',
                'hesabındaki verileri "Hesabım" sayfasında görebilir, e-posta',
            ),
        ],
        "terms": [('"Hesap ayarları" sayfasından istediğin', '"Hesabım" sayfasından istediğin')],
    }

    # pages.0012 (one signup box; the age statement is made by accepting the Terms).
    AGE_0012 = {
        "kvkk": [
            (
                "Kullanım Koşulları'nın (13 yaş şartı dahil) kabul zamanı",
                '"13 yaşından büyüğüm" beyanının ve koşulların kabul zamanı',
            )
        ],
        "privacy": [
            (
                "Kullanım Koşulları'nı (13 yaş şartı dahil) kabul ettiğin zaman",
                '"13 yaşından büyüğüm" beyanını ve koşulları kabul ettiğin zaman',
            ),
            (
                "üye olurken Kullanım Koşulları'nı kabul ederek bunu beyan edersin.",
                "üye olurken bunu beyan edersin.",
            ),
        ],
        "terms": [
            (
                "13 yaşından büyük olman gerekir; kayıt sırasında bu koşulları kabul ederek "
                "bunu beyan etmiş olursun.",
                "13 yaşından büyük olman gerekir.",
            )
        ],
    }

    def _pre_0012(self, kind):
        body = LegalPage.objects.get(kind=kind).body
        for new, old in self.AGE_0012.get(kind, []):
            self.assertIn(new, body)
            body = body.replace(new, old)
        return body

    def test_age_statement_migration_replaces_only_the_previous_drafts(self):
        from importlib import import_module

        from django.apps import apps

        migration = import_module("apps.pages.migrations.0012_age_statement_in_terms")
        current = {kind: LegalPage.objects.get(kind=kind).body for kind in self.AGE_0012}
        for kind in self.AGE_0012:
            old = self._pre_0012(kind)
            self.assertEqual(migration._sha(old), migration.PREVIOUS[kind])
            LegalPage.objects.filter(kind=kind).update(body=old)
        LegalPage.objects.filter(kind="kvkk").update(body="Admin'de düzenlendi.")
        migration.update(apps, None)
        for kind in ("privacy", "terms"):
            self.assertEqual(LegalPage.objects.get(kind=kind).body, current[kind])
            self.assertNotIn('"13 yaşından büyüğüm"', current[kind])
        self.assertEqual(LegalPage.objects.get(kind="kvkk").body, "Admin'de düzenlendi.")

    def _pre_0011(self, kind):
        body = self._pre_0012(kind)
        for new, old in self.ACCOUNT_0011.get(kind, []):
            self.assertIn(new, body)
            body = body.replace(new, old)
        return body

    def test_account_page_migration_replaces_only_the_previous_drafts(self):
        from importlib import import_module

        from django.apps import apps

        migration = import_module("apps.pages.migrations.0011_account_page_names")
        current = {kind: LegalPage.objects.get(kind=kind).body for kind in self.ACCOUNT_0011}
        for kind in self.ACCOUNT_0011:
            old = self._pre_0011(kind)
            self.assertNotIn("Hesap ayarları", old)
            self.assertEqual(migration._sha(old), migration.PREVIOUS[kind])
            LegalPage.objects.filter(kind=kind).update(body=old)
        LegalPage.objects.filter(kind="terms").update(body="Admin'de düzenlendi.")
        migration.update(apps, None)
        for kind in ("contact", "kvkk", "privacy"):
            self.assertEqual(LegalPage.objects.get(kind=kind).body, current[kind])
            self.assertNotIn('"Hesabım"', current[kind])
        self.assertEqual(LegalPage.objects.get(kind="terms").body, "Admin'de düzenlendi.")

    def _pre_0009(self, kind):
        body = self._pre_0011(kind)
        for new, old in self.WEBGUARD_0009[kind]:
            self.assertIn(new, body)
            body = body.replace(new, old)
        return body

    def test_webguard_migration_replaces_only_the_previous_drafts(self):
        from importlib import import_module

        from django.apps import apps

        migration = import_module("apps.pages.migrations.0009_webguard_text_fixes")
        current = {kind: LegalPage.objects.get(kind=kind).body for kind in self.WEBGUARD_0009}
        for kind in self.WEBGUARD_0009:
            old = self._pre_0009(kind)
            self.assertEqual(migration._sha(old), migration.PREVIOUS[kind])
            LegalPage.objects.filter(kind=kind).update(body=old)
        LegalPage.objects.filter(kind="terms").update(body="Admin'de düzenlendi.")
        migration.update(apps, None)
        for kind in ("privacy", "kvkk"):
            self.assertEqual(LegalPage.objects.get(kind=kind).body, current[kind])
        self.assertEqual(LegalPage.objects.get(kind="terms").body, "Admin'de düzenlendi.")

    def test_texts_match_login_records_and_consumer_rules(self):
        pages = {page.kind: page.body for page in LegalPage.objects.all()}
        self.assertIn("tarayıcı bilgisi (user agent)", pages["privacy"])
        self.assertIn("tarayıcı bilgisi", pages["kvkk"])
        self.assertIn("Bu sonuç sana uydu mu?", pages["kvkk"])
        self.assertIn("karşılaştırma", pages["kvkk"])
        self.assertNotIn("kullanarak aşağıdaki koşulları kabul", pages["terms"])
        self.assertNotIn("kullanmaya devam etmen", pages["terms"])
        self.assertIn("6502", pages["terms"])

    def _privacy_without(self, *prefixes):
        privacy = self._pre_0009("privacy")
        for prefix in prefixes:
            line = next(line for line in privacy.splitlines() if line.startswith(prefix))
            privacy = privacy.replace(f"{line}\n", "")
        return privacy

    def _privacy_without_comparison(self):
        return self._privacy_without(self.FEEDBACK, self.COMPARE)

    MEMBER_HINT = "- bk_member: Giriş yaptığında yerleştirilir"

    def test_cookie_policy_lists_every_cookie_the_site_sets(self):
        cookies = LegalPage.objects.get(kind="cookies").body
        for name in ("csrftoken", "sessionid", "messages", "bk_member"):
            self.assertIn(f"- {name}:", cookies)

    def test_member_hint_migration_replaces_only_the_previous_draft(self):
        cookies = LegalPage.objects.get(kind="cookies").body
        line = next(line for line in cookies.splitlines() if line.startswith(self.MEMBER_HINT))
        old = cookies.replace(f"{line}\n", "")
        self._run("0010_member_hint_cookie", "cookies", old, "privacy")
        self.assertEqual(str(LegalPage.objects.get(kind="cookies").last_updated), "2026-12-08")

    def test_feedback_migration_replaces_only_the_previous_draft(self):
        old = self._privacy_without(self.FEEDBACK)
        self._run("0008_result_feedback_notice", "privacy", old, "kvkk")
        # 0008 dates it 8 Dec at least; the later 0011 date (9 Dec) is kept.
        self.assertEqual(str(LegalPage.objects.get(kind="privacy").last_updated), "2026-12-09")

    def test_comparison_migration_replaces_only_the_previous_draft(self):
        old = self._privacy_without_comparison()
        self._run("0007_friend_comparison_notice", "privacy", old, "kvkk")

    def test_optional_notice_migration_replaces_only_the_closed_draft(self):
        terms = self._pre_0009("terms")
        old = terms.replace(self.OPTIONAL, self.CLOSED)
        self._run("0006_membership_optional_notice", "terms", old, "privacy")

    def test_closed_notice_migration_replaces_only_the_previous_draft(self):
        terms = self._pre_0009("terms")
        old = terms.replace(f"- {self.OPTIONAL}\n", "")
        self._run("0005_membership_closed_notice", "terms", old, "privacy")

    def test_gmail_migration_replaces_only_the_brevo_draft(self):
        privacy = self._privacy_without_comparison()
        old = privacy.replace(f" {self.OPTIONAL}", "").replace(
            "Google LLC (Gmail; ABD;", "Brevo (Sendinblue SAS, Fransa;"
        )
        self._run("0004_gmail_email_provider", "privacy", old, "kvkk")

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
