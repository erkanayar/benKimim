from django.core.cache import cache
from django.db import connection
from django.test import TestCase
from django.test.utils import CaptureQueriesContext

from apps.catalog.models import Quiz, QuizSlugHistory
from apps.quizzes.services import publish_quiz
from apps.quizzes.tests.factories import make_match_quiz


class SlugRedirectTests(TestCase):
    def setUp(self):
        cache.clear()
        self.quiz = make_match_quiz(title="Hangi hayvansın?")
        publish_quiz(self.quiz)
        self.quiz.refresh_from_db()
        self.old = self.quiz.slug

    def rename(self, slug):
        self.quiz.slug = slug
        self.quiz.save()

    def test_old_addresses_answer_301_with_suffix_and_query(self):
        self.rename("yeni-adres")
        self.assertEqual(QuizSlugHistory.objects.get().old_slug, self.old)
        for path, target in [
            (f"/test/{self.old}/", "/test/yeni-adres/"),
            (f"/test/{self.old}/coz/", "/test/yeni-adres/coz/"),
            (f"/test/{self.old}/sonuc/baykus/?x=1", "/test/yeni-adres/sonuc/baykus/?x=1"),
        ]:
            with self.subTest(path=path):
                res = self.client.get(path)
                self.assertEqual((res.status_code, res["Location"]), (301, target))
        self.assertEqual(self.client.get("/test/yeni-adres/").status_code, 200)

    def test_chain_of_renames_and_renaming_back(self):
        self.rename("ikinci")
        self.rename("ucuncu")
        self.assertRedirects(
            self.client.get(f"/test/{self.old}/"),
            "/test/ucuncu/",
            301,
            fetch_redirect_response=False,
        )
        self.rename(self.old)  # back to the first slug: it is live again, not a redirect
        self.assertFalse(QuizSlugHistory.objects.filter(old_slug=self.old).exists())
        self.assertEqual(self.client.get(f"/test/{self.old}/").status_code, 200)
        self.assertRedirects(
            self.client.get("/test/ikinci/"),
            f"/test/{self.old}/",
            301,
            fetch_redirect_response=False,
        )

    def test_saves_without_slug_change_record_nothing(self):
        self.quiz.title = "Yeni başlık"
        self.quiz.save()
        self.quiz.save(update_fields=["title"])
        self.assertFalse(QuizSlugHistory.objects.exists())

    def test_unknown_and_non_get_requests_stay_404(self):
        self.rename("yeni-adres")
        self.assertEqual(self.client.get("/test/hic-olmayan/").status_code, 404)
        self.assertEqual(self.client.get("/olmayan/").status_code, 404)
        res = self.client.post(f"/test/{self.old}/tamamla/")
        self.assertEqual(res.status_code, 404)

    def test_live_pages_do_not_query_history(self):
        self.rename("yeni-adres")
        with CaptureQueriesContext(connection) as queries:
            self.assertEqual(self.client.get("/test/yeni-adres/").status_code, 200)
        self.assertFalse(any("quizslughistory" in q["sql"] for q in queries.captured_queries))

    def test_unpublished_quiz_behind_old_slug_is_not_revealed(self):
        self.rename("yeni-adres")
        Quiz.objects.filter(pk=self.quiz.pk).update(status=Quiz.Status.DRAFT)
        self.assertEqual(self.client.get(f"/test/{self.old}/").status_code, 404)
