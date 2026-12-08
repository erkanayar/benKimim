import itertools
import json
import re
from datetime import timedelta

from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.catalog import services
from apps.catalog.models import Category, Quiz
from apps.quizzes.models import Question
from apps.quizzes.tests.factories import make_category, make_quiz


def publish(quiz, **fields):
    defaults = {"status": Quiz.Status.PUBLISHED, "published_at": timezone.now()}
    Quiz.objects.filter(pk=quiz.pk).update(**(defaults | fields))
    services.bump_cache_generation()  # .update() skips signals
    quiz.refresh_from_db()
    return quiz


def jsonld_blocks(response):
    html = response.content.decode()
    return [
        json.loads(block)
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    ]


@override_settings(SITE_URL="https://benkimim.example")
class CatalogTestCase(TestCase):
    def setUp(self):
        cache.clear()
        self.category = make_category(name="Kişilik", description="Kişilik testleri")
        self.live = publish(make_quiz(self.category, title="Işık mısın gölge mi?"))
        self.draft = make_quiz(self.category, title="Taslak test")
        self.archived = make_quiz(self.category, title="Arşiv test", status=Quiz.Status.ARCHIVED)


class HomeTests(CatalogTestCase):
    def test_only_published_quizzes_are_listed(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertContains(response, "Işık mısın gölge mi?")
        self.assertNotContains(response, "Taslak test")
        self.assertNotContains(response, "Arşiv test")
        self.assertContains(response, reverse("catalog:category", args=[self.category.slug]))

    def test_inactive_category_hides_its_quizzes(self):
        Category.objects.filter(pk=self.category.pk).update(is_active=False)
        services.bump_cache_generation()
        response = self.client.get(reverse("catalog:home"))
        self.assertNotContains(response, "Işık mısın gölge mi?")
        self.assertContains(response, "Testler çok yakında burada")

    def test_hero_counts_only_published_quizzes(self):
        published = Quiz.objects.filter(status=Quiz.Status.PUBLISHED).count()
        response = self.client.get(reverse("catalog:home"))
        self.assertContains(response, f"{published} test · tamamen ücretsiz")

    def test_query_count_cold_and_cached(self):
        # featured, popular, newest, categories; then everything comes from the cache.
        with self.assertNumQueries(4):
            self.client.get(reverse("catalog:home"))
        with self.assertNumQueries(0):
            self.client.get(reverse("catalog:home"))

    def test_query_count_does_not_grow_with_quizzes(self):
        for i in range(10):
            publish(make_quiz(make_category(name=f"Kategori {i}"), title=f"Test {i}"))
        with self.assertNumQueries(4):
            self.client.get(reverse("catalog:home"))

    def test_saving_a_quiz_invalidates_the_cache(self):
        self.client.get(reverse("catalog:home"))
        self.live.title = "Yeni başlık"
        self.live.save()
        self.assertContains(self.client.get(reverse("catalog:home")), "Yeni başlık")

    def test_question_change_invalidates_card_counts(self):
        self.client.get(reverse("catalog:home"))
        Question.objects.create(quiz=self.live, text="Soru?", order=1)
        self.assertContains(self.client.get(reverse("catalog:home")), "1 soru")

    def test_meta_and_structured_data(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertContains(
            response, "<title>benkimim? – Kendini keşfetmenin en eğlenceli yolu</title>", html=False
        )
        self.assertContains(response, '<link rel="canonical" href="https://benkimim.example/">')
        self.assertContains(response, '<meta name="robots" content="index, follow">')
        self.assertContains(
            response,
            '<meta property="og:image" content="https://benkimim.example/static/img/og-default.png">',
        )
        types = {block["@type"] for block in jsonld_blocks(response)}
        self.assertEqual(types, {"WebSite", "Organization"})

    def test_public_cache_header(self):
        response = self.client.get(reverse("catalog:home"))
        for part in ("public", "s-maxage=60", "stale-while-revalidate=300"):
            self.assertIn(part, response["Cache-Control"])
        self.assertFalse(response.cookies)

    def test_new_badge_only_for_recent_quizzes(self):
        self.assertContains(self.client.get(reverse("catalog:home")), "Yeni</span>")
        publish(self.live, published_at=timezone.now() - timedelta(days=30))
        self.assertNotContains(self.client.get(reverse("catalog:home")), "Yeni</span>")


class QuizListTests(CatalogTestCase):
    def test_pagination_and_canonical(self):
        for i in range(services.PAGE_SIZE + 1):
            publish(make_quiz(self.category, title=f"Sayfa testi {i}"))
        first = self.client.get(reverse("catalog:quiz_list"))
        self.assertEqual(first.context["page_obj"].paginator.num_pages, 2)
        self.assertContains(
            first, '<link rel="canonical" href="https://benkimim.example/testler/">'
        )
        self.assertContains(first, 'href="?sayfa=2"')

        second = self.client.get(reverse("catalog:quiz_list"), {"sayfa": 2, "siralama": "yeni"})
        self.assertContains(second, "<title>Tüm Testler – Sayfa 2 – benkimim?</title>", html=False)
        self.assertContains(
            second, '<link rel="canonical" href="https://benkimim.example/testler/?sayfa=2">'
        )
        self.assertContains(second, 'href="?siralama=yeni"')  # back to page 1, keeps sort

    def test_invalid_page_and_sort_fall_back(self):
        response = self.client.get(reverse("catalog:quiz_list"), {"sayfa": "abc", "siralama": "x"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["sort"], services.Sort.POPULAR)
        self.assertEqual(response.context["page_obj"].number, 1)

    def test_sorting(self):
        popular = publish(
            make_quiz(self.category, title="Popüler"),
            completion_count=50,
            published_at=timezone.now() - timedelta(days=3),
        )
        newest = publish(make_quiz(self.category, title="En yeni"))
        by_popular = self.client.get(reverse("catalog:quiz_list")).context["page_obj"]
        self.assertEqual(by_popular.object_list[0], popular)
        by_new = self.client.get(reverse("catalog:quiz_list"), {"siralama": "yeni"})
        self.assertEqual(by_new.context["page_obj"].object_list[0], newest)

    def test_query_count(self):
        for i in range(5):
            publish(make_quiz(make_category(name=f"K{i}"), title=f"T{i}"))
        # count, page rows, categories (cold cache)
        with self.assertNumQueries(3):
            self.client.get(reverse("catalog:quiz_list"))


class CategoryTests(CatalogTestCase):
    def test_category_page(self):
        other = publish(make_quiz(make_category(name="Eğlence"), title="Başka kategori"))
        response = self.client.get(reverse("catalog:category", args=[self.category.slug]))
        self.assertContains(response, "Işık mısın gölge mi?")
        self.assertNotContains(response, other.title)
        self.assertNotContains(response, "Taslak test")
        self.assertContains(response, "<title>Kişilik Testleri – benkimim?</title>", html=False)
        types = [block["@type"] for block in jsonld_blocks(response)]
        self.assertIn("BreadcrumbList", types)

    def test_unknown_or_inactive_category_is_404(self):
        self.assertEqual(self.client.get("/kategori/yok/").status_code, 404)
        Category.objects.filter(pk=self.category.pk).update(is_active=False)
        url = reverse("catalog:category", args=[self.category.slug])
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_empty_category_shows_empty_state(self):
        empty = make_category(name="Boş")
        response = self.client.get(reverse("catalog:category", args=[empty.slug]))
        self.assertContains(response, "Burada henüz test yok")


class SearchTests(CatalogTestCase):
    def test_turkish_normalization(self):
        for query in ("ışık", "IŞIK", "isik", "GÖLGE", "golge mi"):
            with self.subTest(query=query):
                response = self.client.get(reverse("catalog:search"), {"q": query})
                self.assertContains(response, "Işık mısın gölge mi?")

    def test_all_terms_must_match_and_drafts_are_hidden(self):
        response = self.client.get(reverse("catalog:search"), {"q": "ışık yok-boyle-kelime"})
        self.assertContains(response, "Sonuç bulunamadı")
        response = self.client.get(reverse("catalog:search"), {"q": "taslak"})
        self.assertNotContains(response, "Taslak test")

    def test_search_is_noindex_and_not_publicly_cached(self):
        response = self.client.get(reverse("catalog:search"), {"q": "ışık"})
        self.assertContains(response, '<meta name="robots" content="noindex, follow">')
        self.assertNotIn("Cache-Control", response)

    def test_empty_query_shows_categories(self):
        response = self.client.get(reverse("catalog:search"))
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context["page_obj"])
        self.assertContains(response, "Kişilik")

    def test_query_is_escaped_and_bounded(self):
        response = self.client.get(
            reverse("catalog:search"), {"q": "<script>x</script>" + "a" * 300}
        )
        self.assertNotContains(response, "<script>x</script>")
        self.assertEqual(len(response.context["query"]), services.SEARCH_MAX_LENGTH)


class QuizDetailTests(CatalogTestCase):
    def test_published_quiz_detail(self):
        response = self.client.get(self.live.get_absolute_url())
        self.assertContains(response, "<h1", count=1)
        self.assertContains(response, "Işık mısın gölge mi?")
        self.assertContains(
            response,
            f'<link rel="canonical" href="https://benkimim.example{self.live.get_absolute_url()}">',
        )
        crumbs = next(b for b in jsonld_blocks(response) if b["@type"] == "BreadcrumbList")
        self.assertEqual(
            [item["name"] for item in crumbs["itemListElement"]],
            ["Ana sayfa", "Kişilik", "Işık mısın gölge mi?"],
        )

    def test_seo_fields_override_title_and_description(self):
        publish(self.live, seo_title="Özel başlık", seo_description="Özel açıklama")
        response = self.client.get(self.live.get_absolute_url())
        self.assertContains(response, "<title>Özel başlık – benkimim?</title>", html=False)
        self.assertContains(response, '<meta name="description" content="Özel açıklama">')

    def test_draft_and_archived_are_404(self):
        for quiz in (self.draft, self.archived):
            with self.subTest(status=quiz.status):
                response = self.client.get(quiz.get_absolute_url())
                self.assertEqual(response.status_code, 404)
                self.assertContains(response, "Bu sayfayı bulamadık", status_code=404)

    def test_similar_quizzes_prefer_same_category(self):
        same = publish(make_quiz(self.category, title="Aynı kategori"))
        other = publish(make_quiz(make_category(name="Başka"), title="Başka kategori"))
        similar = self.client.get(self.live.get_absolute_url()).context["similar"]
        self.assertEqual(similar, [same, other])

    def test_query_count_cold_and_cached(self):
        publish(make_quiz(self.category, title="Benzer"))
        with self.assertNumQueries(3):  # quiz, same-category similar, fill-up from others
            self.client.get(self.live.get_absolute_url())
        with self.assertNumQueries(0):
            self.client.get(self.live.get_absolute_url())

    def test_unknown_slug_is_not_cached(self):
        self.client.get("/test/olmayan-test/")
        self.assertNotIn("olmayan-test", str(cache._cache.keys()))

    def test_description_is_escaped(self):
        publish(self.live, description="<b>kalın</b>\n\nİkinci paragraf")
        response = self.client.get(self.live.get_absolute_url())
        self.assertContains(response, "&lt;b&gt;kalın&lt;/b&gt;")
        self.assertContains(response, "<p>İkinci paragraf</p>", html=False)


class HeadingOrderTests(CatalogTestCase):
    def test_list_pages_do_not_skip_from_h1_to_h3(self):
        for url in (
            reverse("catalog:quiz_list"),
            reverse("catalog:category", args=[self.category.slug]),
            reverse("catalog:search") + "?q=gölge",
        ):
            with self.subTest(url=url):
                levels = [int(n) for n in re.findall(r"<h([1-6])", self.client.get(url).text)]
                self.assertIn(3, levels)
                self.assertTrue(all(b - a <= 1 for a, b in itertools.pairwise(levels)), levels)
