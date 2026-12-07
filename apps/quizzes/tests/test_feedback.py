from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.quizzes import feedback
from apps.quizzes.models import Outcome, QuizAttempt
from apps.quizzes.tests.factories import make_match_quiz
from apps.quizzes.tests.test_compare import published, solve


class ResultFeedbackTests(TestCase):
    def setUp(self):
        cache.clear()
        self.quiz = published(make_match_quiz, title="Hangi hayvansın?")
        self.owner = Client()
        self.attempt = solve(self.owner, self.quiz)
        self.url = reverse("quizzes:feedback", args=[self.attempt.public_id])

    def send(self, value, client=None, json=True):
        headers = {"HTTP_ACCEPT": "application/json"} if json else {}
        return (client or self.owner).post(self.url, {"fit": value}, **headers)

    def counts(self):
        outcome = Outcome.objects.get(pk=self.attempt.outcome_id)
        return outcome.fit_yes, outcome.fit_no

    def test_result_page_asks_the_question(self):
        page = self.owner.get(reverse("quizzes:result", args=[self.attempt.public_id]))
        self.assertContains(page, "Bu sonuç sana uydu mu?")
        self.assertContains(page, f'action="{self.url}"')
        self.assertContains(page, 'aria-pressed="false"', count=2)
        self.assertContains(page, "data-feedback-status></p>")

    def test_answer_is_stored_and_counted(self):
        version = self.quiz.version
        response = self.send("1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"fit": True})
        self.attempt.refresh_from_db()
        self.assertIs(self.attempt.fit, True)
        self.assertEqual(self.counts(), (1, 0))
        self.quiz.refresh_from_db()
        self.assertEqual(self.quiz.version, version)  # counters never bump the version

    def test_changing_the_answer_moves_the_count(self):
        self.send("1")
        self.send("0")
        self.assertEqual(self.counts(), (0, 1))
        self.send("0")  # same answer again: no double count
        self.assertEqual(self.counts(), (0, 1))

    def test_page_shows_the_saved_answer(self):
        self.send("0")
        page = self.owner.get(reverse("quizzes:result", args=[self.attempt.public_id]))
        self.assertContains(page, 'value="0" class="btn btn-primary" aria-pressed="true"')
        self.assertContains(page, "Teşekkürler!")

    def test_works_without_javascript(self):
        response = self.send("1", json=False)
        self.assertEqual(response.status_code, 303)
        result = reverse("quizzes:result", args=[self.attempt.public_id])
        self.assertEqual(response["Location"], f"{result}#geri-bildirim")
        self.assertEqual(self.counts(), (1, 0))

    def test_invalid_value(self):
        for value in ("", "2", "evet"):
            self.assertEqual(self.send(value).status_code, 400)
        self.assertEqual(self.counts(), (0, 0))

    def test_only_the_owner_can_answer(self):
        self.assertEqual(self.send("1", client=Client()).status_code, 404)
        self.assertEqual(self.counts(), (0, 0))

    def test_member_can_answer_from_another_device(self):
        user = get_user_model().objects.create_user("uye", password="x-Parola-123")
        QuizAttempt.objects.filter(pk=self.attempt.pk).update(user=user, expires_at=None)
        other = Client()
        other.force_login(user)
        self.assertEqual(self.send("1", client=other).status_code, 200)

    def test_expired_result(self):
        QuizAttempt.objects.filter(pk=self.attempt.pk).update(
            expires_at=timezone.now() - timedelta(1)
        )
        self.assertEqual(self.send("1").status_code, 404)

    def test_get_is_not_allowed(self):
        self.assertEqual(self.owner.get(self.url).status_code, 405)

    def test_csrf_is_required(self):
        client = Client(enforce_csrf_checks=True)
        attempt = solve(Client(), self.quiz)
        session = client.session
        session["attempts"] = [str(attempt.public_id)]
        session.save()
        url = reverse("quizzes:feedback", args=[attempt.public_id])
        self.assertEqual(client.post(url, {"fit": "1"}).status_code, 403)

    @override_settings(FEEDBACK_RATE_LIMIT=2)
    def test_rate_limit(self):
        self.assertEqual(self.send("1").status_code, 200)
        self.assertEqual(self.send("0").status_code, 200)
        response = self.send("1")
        self.assertEqual(response.status_code, 429)
        self.assertEqual(self.counts(), (0, 1))

    def test_totals_outlive_the_result(self):
        self.send("1")
        QuizAttempt.objects.filter(pk=self.attempt.pk).delete()
        self.assertEqual(self.counts(), (1, 0))

    def test_count_never_goes_below_zero(self):
        self.send("1")
        Outcome.objects.filter(pk=self.attempt.outcome_id).update(fit_yes=0)
        self.send("0")
        self.assertEqual(self.counts(), (0, 1))


class FeedbackAdminTests(TestCase):
    def test_summary(self):
        self.assertEqual(feedback.summary(0, 0), "–")
        self.assertEqual(feedback.summary(None, None), "–")
        self.assertEqual(feedback.summary(3, 1), "%75 uydu (4 cevap)")

    def test_admin_shows_the_totals(self):
        cache.clear()
        quiz = published(make_match_quiz)
        attempt = solve(Client(), quiz)
        Outcome.objects.filter(pk=attempt.outcome_id).update(fit_yes=3, fit_no=1)
        admin = get_user_model().objects.create_superuser("admin", "a@example.com", "pw-12345!")
        client = Client()
        client.force_login(admin)
        listing = client.get(reverse("admin:catalog_quiz_changelist"))
        self.assertContains(listing, "%75 uydu (4 cevap)")
        change = client.get(reverse("admin:catalog_quiz_change", args=[quiz.pk]))
        self.assertContains(change, "%75 uydu (4 cevap)")
