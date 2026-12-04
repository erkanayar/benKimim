from django.test import SimpleTestCase, TestCase

from apps.core.text import tr_lower, tr_normalize, tr_slugify


class TrSlugifyTests(SimpleTestCase):
    def test_documented_examples(self):
        self.assertEqual(tr_slugify("Işık Ölçüsü"), "isik-olcusu")
        self.assertEqual(tr_slugify("İSTANBUL"), "istanbul")

    def test_all_turkish_letters(self):
        self.assertEqual(tr_slugify("çğıöşü ÇĞIİÖŞÜ"), "cgiosu-cgiiosu")

    def test_dotless_capital_i_is_not_lost(self):
        self.assertEqual(tr_slugify("IŞIK"), "isik")

    def test_circumflex_letters(self):
        self.assertEqual(tr_slugify("Kâğıt Hâlâ Îman Ûmit"), "kagit-hala-iman-umit")

    def test_punctuation_and_spaces(self):
        self.assertEqual(
            tr_slugify("  Hangi Hayvanı Temsil Ediyorsun?! "),
            "hangi-hayvani-temsil-ediyorsun",
        )
        self.assertEqual(tr_slugify("Zihinsel yaşın kaç? (2026)"), "zihinsel-yasin-kac-2026")

    def test_empty_and_symbol_only(self):
        self.assertEqual(tr_slugify(""), "")
        self.assertEqual(tr_slugify("?!*"), "")

    def test_non_string_input(self):
        self.assertEqual(tr_slugify(2026), "2026")


class TrLowerTests(SimpleTestCase):
    def test_turkish_case_rules(self):
        self.assertEqual(tr_lower("IĞDIR İZMİR"), "ığdır izmir")

    def test_normalize_for_search(self):
        self.assertEqual(tr_normalize("Işık"), tr_normalize("ISIK"))
        self.assertEqual(tr_normalize("Şehir ÇİÇEĞİ"), "sehir cicegi")


class UniqueSlugTests(TestCase):
    def test_empty_source_and_long_titles(self):
        from apps.catalog.models import Category

        self.assertEqual(Category.objects.create(name="???").slug, "icerik")
        long_name = "Çok " * 40
        first = Category.objects.create(name=long_name[:80])
        second = Category.objects.create(name=long_name[:80])
        self.assertLessEqual(len(second.slug), 90)
        self.assertTrue(second.slug.endswith("-2"))
        self.assertNotEqual(first.slug, second.slug)
