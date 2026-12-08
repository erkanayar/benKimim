from django.urls import reverse

from apps.catalog import services
from apps.catalog.models import Category
from apps.quizzes.tests.factories import make_category, make_quiz

from .test_views import CatalogTestCase, publish

URL = reverse("catalog:search_suggestions")


class SearchSuggestionTests(CatalogTestCase):
    def results(self, query):
        response = self.client.get(URL, {"q": query})
        self.assertEqual(response.status_code, 200)
        return response.json()["results"]

    def test_returns_display_fields_only(self):
        [item] = self.results("ışık")
        self.assertEqual(
            item,
            {
                "title": "Işık mısın gölge mi?",
                "url": self.live.get_absolute_url(),
                "category": "Kişilik",
                "color": self.category.color,
                "image": "",
            },
        )

    def test_short_or_blank_query_returns_nothing(self):
        for query in ("", " ", "ı", " I ", "a"):
            with self.subTest(query=query):
                self.assertEqual(self.results(query), [])

    def test_turkish_characters_match_both_ways(self):
        publish(make_quiz(self.category, title="Ilık mı sıcak mı?"))
        for query in ("ılık", "ILIK", "ilik", "İlik", "IŞI", "gölge"):
            with self.subTest(query=query):
                self.assertTrue(self.results(query), query)
        self.assertEqual([r["title"] for r in self.results("ılık")], ["Ilık mı sıcak mı?"])

    def test_drafts_archived_and_inactive_categories_are_hidden(self):
        self.assertEqual(self.results("taslak"), [])
        self.assertEqual(self.results("arşiv"), [])
        Category.objects.filter(pk=self.category.pk).update(is_active=False)
        self.assertEqual(self.results("ışık"), [])

    def test_result_limit_and_popular_first(self):
        other = make_category(name="Eğlence", color=Category.Color.PINK)
        for number in range(services.SUGGEST_SIZE + 3):
            publish(make_quiz(other, title=f"Kahve testi {number}"), completion_count=number)
        titles = [r["title"] for r in self.results("kahve")]
        self.assertEqual(len(titles), services.SUGGEST_SIZE)
        self.assertEqual(titles[0], f"Kahve testi {services.SUGGEST_SIZE + 2}")

    def test_single_query_regardless_of_result_count(self):
        other = make_category(name="Eğlence")
        for number in range(5):
            publish(make_quiz(other, title=f"Kahve testi {number}"))
        with self.assertNumQueries(1):
            self.client.get(URL, {"q": "kahve"})

    def test_short_query_runs_no_query(self):
        with self.assertNumQueries(0):
            self.client.get(URL, {"q": "k"})

    def test_publicly_cacheable_json(self):
        response = self.client.get(URL, {"q": "ışık"})
        self.assertEqual(response["Content-Type"], "application/json")
        self.assertIn("public", response["Cache-Control"])
        self.assertIn("max-age=60", response["Cache-Control"])

    def test_only_get(self):
        self.assertEqual(self.client.post(URL, {"q": "ışık"}).status_code, 405)

    def test_long_query_is_bounded(self):
        self.assertEqual(self.results("ışık " + "a" * 300), [])
        self.assertEqual(self.results("ışık" + " " * 300), self.results("ışık"))


class SearchFormMarkupTests(CatalogTestCase):
    def test_search_boxes_carry_the_suggest_hooks(self):
        for url in (reverse("catalog:home"), reverse("catalog:search")):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertContains(response, "data-search-suggest")
                self.assertContains(response, f'data-suggest-url="{URL}"')
                self.assertContains(response, 'role="listbox"')
                self.assertContains(response, "js/search-suggest")
