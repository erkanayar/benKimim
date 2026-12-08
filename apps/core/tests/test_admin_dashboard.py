from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.ai.models import AIUsage
from apps.catalog.models import Quiz
from apps.core import admin_dashboard
from apps.quizzes.models import QuizAttempt
from apps.quizzes.services import publish_quiz
from apps.quizzes.tests.factories import make_category, make_match_quiz


class AdminDashboardTests(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_superuser("admin", "a@example.com", "pw-12345!")
        self.client.force_login(user)
        category = make_category()
        self.live = make_match_quiz(category=category, title="Hangi mevsimsin?")
        publish_quiz(self.live)
        make_match_quiz(category=category, title="Taslak test")
        outcome = self.live.outcomes.get(title="Tilki")
        outcome.fit_yes, outcome.fit_no = 1, 3
        outcome.save()
        QuizAttempt.objects.create(
            quiz=self.live, quiz_version=1, outcome=outcome, answers_hash="x", fit=False
        )
        AIUsage.objects.create(model="m", cost_usd=Decimal("0.25"), status="ok")

    def test_figures(self):
        data = admin_dashboard.build()
        self.assertEqual(data["quizzes"], {"published": 1, "draft": 1, "archived": 0})
        self.assertEqual(data["results"]["today"], 1)
        self.assertEqual(data["ai"]["calls"], 1)
        self.assertEqual(data["ai"]["cost"], Decimal("0.25"))
        self.assertEqual(data["fit"], {"percent": 25, "total": 4})
        self.assertEqual([o["title"] for o in data["weak_outcomes"]], ["Tilki"])
        self.assertEqual([q["title"] for q in data["drafts"]], ["Taslak test"])
        self.assertEqual(data["top_quizzes"][0]["fit"]["percent"], 25)

    def test_home_page(self):
        with self.assertNumQueries(11):  # fixed: session, user, 8 dashboard queries, AI key check
            response = self.client.get(reverse("admin:index"))
        self.assertContains(response, "Yayındaki testler")
        self.assertContains(response, "Hangi mevsimsin?")
        self.assertContains(response, "Uymadı")
        self.assertContains(
            response,
            reverse("admin:catalog_quiz_preview", args=[Quiz.objects.get(title="Taslak test").pk]),
        )
        self.assertContains(response, "css/admin.css")
        self.assertContains(response, "Tüm bölümler")  # the usual model list stays

    def test_empty_site(self):
        QuizAttempt.objects.all().delete()
        Quiz.objects.all().delete()
        response = self.client.get(reverse("admin:index"))
        self.assertContains(response, "Henüz sonuç yok")

    def test_quiz_list_badges_and_preview_link(self):
        response = self.client.get(reverse("admin:catalog_quiz_changelist"))
        self.assertContains(response, 'class="bk-tag bk-status-published"')
        self.assertContains(response, reverse("admin:catalog_quiz_preview", args=[self.live.pk]))
