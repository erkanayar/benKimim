import re
import uuid
from datetime import timedelta

from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.catalog.models import Quiz
from apps.quizzes.models import Option, OptionWeight, Outcome, QuizAttempt
from apps.quizzes.services import publish_quiz, unpublish_quiz
from apps.quizzes.tests.factories import make_match_quiz, make_range_quiz, make_trait_quiz


def answer_data(quiz, pick=0, version=None):
    data = {"version": quiz.version if version is None else version}
    for question in quiz.questions.order_by("order"):
        data[f"q{question.id}"] = question.options.order_by("order")[pick].id
    return data


class PlayTestCase(TestCase):
    def setUp(self):
        cache.clear()
        self.quiz = make_match_quiz(title="Hangi hayvansın?")
        publish_quiz(self.quiz)
        self.quiz.refresh_from_db()
        self.complete_url = reverse("quizzes:complete", args=[self.quiz.slug])

    def complete(self, data, json=True, **extra):
        headers = {"HTTP_ACCEPT": "application/json"} if json else {}
        return self.client.post(self.complete_url, data, **headers, **extra)


class PlayPageTests(PlayTestCase):
    def test_play_page_has_no_scoring_data(self):
        response = self.client.get(reverse("quizzes:play", args=[self.quiz.slug]))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        for question in self.quiz.questions.all():
            self.assertIn(f'name="q{question.id}"', html)
        for word in ("weight", "points", "outcome", "Baykuş", "Tilki", "tie_break"):
            self.assertNotIn(word, html)
        self.assertContains(response, '<meta name="robots" content="noindex, follow">')
        canonical = (
            f'<link rel="canonical" href="http://localhost:8000{self.quiz.get_absolute_url()}">'
        )
        self.assertContains(response, canonical)
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, "js/quiz-player.js")
        self.assertIn("no-store", response["Cache-Control"])
        self.assertIn("private", response["Cache-Control"])

    def test_draft_quiz_cannot_be_played_or_completed(self):
        Quiz.objects.filter(pk=self.quiz.pk).update(status=Quiz.Status.DRAFT)
        self.assertEqual(
            self.client.get(reverse("quizzes:play", args=[self.quiz.slug])).status_code, 404
        )
        self.assertEqual(self.complete(answer_data(self.quiz)).status_code, 404)

    def test_detail_page_links_to_play(self):
        response = self.client.get(self.quiz.get_absolute_url())
        self.assertContains(response, reverse("quizzes:play", args=[self.quiz.slug]))

    def test_play_page_query_count_is_cached(self):
        url = reverse("quizzes:play", args=[self.quiz.slug])
        self.client.get(url)
        with self.assertNumQueries(1):  # the quiz row; questions come from the cache
            self.client.get(url)


class CompleteTests(PlayTestCase):
    def test_full_flow_json(self):
        response = self.complete(answer_data(self.quiz, pick=1))
        self.assertEqual(response.status_code, 200)
        attempt = QuizAttempt.objects.get()
        self.assertEqual(response.json(), {"redirect": f"/sonuc/{attempt.public_id}/"})
        self.assertEqual(attempt.outcome.title, "Tilki")
        self.assertEqual(attempt.quiz_version, self.quiz.version)
        self.assertEqual(len(attempt.answers), 2)
        self.assertEqual(attempt.answers[0]["option"], "Seçenek 2")
        self.assertEqual(attempt.outcome_snapshot["outcome"]["title"], "Tilki")
        self.assertEqual(len(attempt.answers_hash), 64)
        self.assertEqual(len(attempt.client_key), 64)
        self.assertNotIn("127.0.0.1", attempt.client_key)
        self.assertAlmostEqual(
            attempt.expires_at, timezone.now() + timedelta(days=30), delta=timedelta(minutes=1)
        )
        self.quiz.refresh_from_db()
        self.assertEqual(self.quiz.completion_count, 1)
        self.assertIn(str(attempt.public_id), self.client.session["attempts"])

    def test_form_post_redirects_with_303(self):
        response = self.complete(answer_data(self.quiz), json=False)
        attempt = QuizAttempt.objects.get()
        self.assertEqual(response.status_code, 303)
        self.assertEqual(response["Location"], f"/sonuc/{attempt.public_id}/")

    def test_same_answers_give_same_hash(self):
        self.complete(answer_data(self.quiz))
        self.complete(answer_data(self.quiz))
        hashes = set(QuizAttempt.objects.values_list("answers_hash", flat=True))
        self.assertEqual(len(hashes), 1)

    def test_missing_answer(self):
        data = answer_data(self.quiz)
        last = self.quiz.questions.order_by("order").last()
        del data[f"q{last.id}"]
        response = self.complete(data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "missing")
        self.assertEqual(response.json()["question_id"], last.id)
        self.assertFalse(QuizAttempt.objects.exists())

    def test_option_from_another_question(self):
        first, second = self.quiz.questions.order_by("order")
        data = answer_data(self.quiz)
        data[f"q{first.id}"] = second.options.first().id
        response = self.complete(data)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["question_id"], first.id)

    def test_option_from_another_quiz(self):
        other = make_range_quiz(title="Başka test")
        data = answer_data(self.quiz)
        first = self.quiz.questions.order_by("order").first()
        data[f"q{first.id}"] = Option.objects.filter(question__quiz=other).first().id
        self.assertEqual(self.complete(data).status_code, 400)

    def test_question_from_another_quiz_and_garbage(self):
        other = make_range_quiz(title="Başka test")
        data = answer_data(self.quiz)
        foreign = other.questions.first()
        data[f"q{foreign.id}"] = foreign.options.first().id
        self.assertEqual(self.complete(data).status_code, 400)
        data = answer_data(self.quiz)
        data[next(k for k in data if k.startswith("q"))] = "abc"
        self.assertEqual(self.complete(data).json()["error"], "invalid")

    def test_stale_version(self):
        response = self.complete(answer_data(self.quiz, version=self.quiz.version - 1))
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()["error"], "stale")

    def test_content_change_bumps_version_and_rejects_old_answers(self):
        old = answer_data(self.quiz)
        question = self.quiz.questions.first()
        question.text = "Değişti"
        question.save()
        self.quiz.refresh_from_db()
        self.assertEqual(self.complete(old).json()["error"], "stale")
        response = self.client.get(reverse("quizzes:play", args=[self.quiz.slug]))
        self.assertContains(response, "Değişti")  # version-keyed cache is fresh

    def test_republished_quiz_is_scored_with_its_new_content(self):
        """Archive → edit → publish again: version-keyed caches must not serve old scoring."""
        self.client.get(reverse("quizzes:play", args=[self.quiz.slug]))
        self.complete(answer_data(self.quiz))  # warms the questions and snapshot caches
        unpublish_quiz(self.quiz)
        fox = Outcome.objects.get(quiz=self.quiz, title="Tilki")
        owl = Outcome.objects.get(quiz=self.quiz, title="Baykuş")
        for weight in OptionWeight.objects.filter(option__question__quiz=self.quiz):
            weight.outcome = fox if weight.outcome_id == owl.pk else owl  # swap the outcomes
            weight.save()
        old_version = self.quiz.version
        publish_quiz(self.quiz)
        self.quiz.refresh_from_db()
        self.assertGreater(self.quiz.version, old_version)
        self.assertEqual(self.complete(answer_data(self.quiz)).status_code, 200)
        attempt = QuizAttempt.objects.order_by("-created_at").first()
        self.assertEqual(attempt.outcome_snapshot["outcome"]["title"], "Tilki")

    def test_odd_digit_field_names_are_ignored_not_a_crash(self):
        data = answer_data(self.quiz)
        data["q²"] = "1"  # "q²": str.isdigit() is True, int() fails
        self.assertEqual(self.complete(data).status_code, 200)
        bad = answer_data(self.quiz)
        bad[next(name for name in bad if name.startswith("q"))] = "x"
        response = self.complete(bad)
        self.assertEqual((response.status_code, response.json()["error"]), (400, "invalid"))

    def test_publishing_a_live_quiz_again_keeps_its_version(self):
        version = self.quiz.version
        publish_quiz(self.quiz)
        self.quiz.refresh_from_db()
        self.assertEqual(self.quiz.version, version)

    def test_csrf_is_required(self):
        client = self.client_class(enforce_csrf_checks=True)
        response = client.post(self.complete_url, answer_data(self.quiz))
        self.assertEqual(response.status_code, 403)

    def test_get_is_not_allowed(self):
        self.assertEqual(self.client.get(self.complete_url).status_code, 405)

    @override_settings(COMPLETE_RATE_LIMIT=2)
    def test_rate_limit(self):
        for _ in range(2):
            self.assertEqual(self.complete(answer_data(self.quiz)).status_code, 200)
        response = self.complete(answer_data(self.quiz))
        self.assertEqual(response.status_code, 429)
        self.assertEqual(response.json()["error"], "rate_limited")
        self.assertEqual(QuizAttempt.objects.count(), 2)

    def test_noscript_error_rerenders_with_choices(self):
        data = answer_data(self.quiz)
        first, last = self.quiz.questions.order_by("order")
        del data[f"q{last.id}"]
        response = self.complete(data, json=False)
        self.assertEqual(response.status_code, 400)
        self.assertContains(response, "Lütfen bu soruyu cevapla.", status_code=400)
        chosen = data[f"q{first.id}"]
        self.assertRegex(response.content.decode(), rf'value="{chosen}" class="sr-only" checked')
        self.assertContains(response, f'data-error-question="{last.id}"', status_code=400)


class ResultTests(PlayTestCase):
    def finish(self, client=None):
        (client or self.client).post(
            self.complete_url, answer_data(self.quiz), HTTP_ACCEPT="application/json"
        )
        return QuizAttempt.objects.latest("created_at")

    def test_disclaimer_follows_content_type(self):
        attempt = self.finish()
        url = reverse("quizzes:result", args=[attempt.public_id])
        self.assertNotContains(self.client.get(url), "Kendini tanıma amaçlıdır")
        Quiz.objects.filter(pk=self.quiz.pk).update(
            content_type_note=Quiz.ContentType.SELF_REFLECTION
        )
        response = self.client.get(url)
        self.assertContains(response, "Kendini tanıma amaçlıdır")
        self.assertNotContains(response, "eğlence amaçlıdır")

    def test_owner_sees_result_with_private_headers(self):
        attempt = self.finish()
        response = self.client.get(reverse("quizzes:result", args=[attempt.public_id]))
        self.assertContains(response, "Baykuş")
        self.assertContains(response, "eğlence amaçlıdır")
        self.assertIn("no-store", response["Cache-Control"])
        self.assertIn("private", response["Cache-Control"])
        self.assertEqual(response["X-Robots-Tag"], "noindex, nofollow")
        self.assertContains(response, '<meta name="robots" content="noindex, follow">')
        share = reverse("quizzes:outcome", args=[self.quiz.slug, attempt.outcome.slug])
        self.assertContains(response, f'data-url="http://localhost:8000{share}"')
        self.assertContains(response, "https://wa.me/?text=")

    def test_other_session_gets_404(self):
        attempt = self.finish()
        stranger = self.client_class()
        url = reverse("quizzes:result", args=[attempt.public_id])
        self.assertEqual(stranger.get(url).status_code, 404)
        self.assertEqual(self.client.get(f"/sonuc/{uuid.uuid4()}/").status_code, 404)

    def test_expired_attempt_is_gone(self):
        attempt = self.finish()
        QuizAttempt.objects.filter(pk=attempt.pk).update(expires_at=timezone.now())
        url = reverse("quizzes:result", args=[attempt.public_id])
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_result_survives_content_edits(self):
        attempt = self.finish()
        Outcome.objects.filter(pk=attempt.outcome_id).update(title="Yeni ad")
        response = self.client.get(reverse("quizzes:result", args=[attempt.public_id]))
        self.assertContains(response, "Baykuş")
        self.assertNotContains(response, "Yeni ad")

    def test_user_content_is_escaped(self):
        Outcome.objects.filter(quiz=self.quiz).update(short_description="<script>x()</script>")
        self.quiz.bump_version_if_published()
        self.quiz.refresh_from_db()
        attempt = self.finish()
        response = self.client.get(reverse("quizzes:result", args=[attempt.public_id]))
        self.assertNotContains(response, "<script>x()</script>")
        self.assertContains(response, "&lt;script&gt;x()&lt;/script&gt;")


class TraitResultTests(TestCase):
    def test_profile_layout_shows_trait_bars(self):
        cache.clear()
        quiz = make_trait_quiz(title="Profil testi", result_layout=Quiz.ResultLayout.PROFILE)
        publish_quiz(quiz)
        quiz.refresh_from_db()
        self.client.post(
            reverse("quizzes:complete", args=[quiz.slug]),
            answer_data(quiz),
            HTTP_ACCEPT="application/json",
        )
        attempt = QuizAttempt.objects.get()
        self.assertEqual(attempt.outcome_snapshot["traits"][0]["name"], "Sosyallik")
        response = self.client.get(reverse("quizzes:result", args=[attempt.public_id]))
        self.assertContains(response, "Profilin")
        self.assertRegex(
            response.content.decode(),
            r'<meter class="result-meter[^"]*" min="0" max="100" value="100"',
        )


class OutcomePageTests(PlayTestCase):
    def test_public_outcome_page(self):
        outcome = self.quiz.outcomes.get(title="Tilki")
        url = reverse("quizzes:outcome", args=[self.quiz.slug, outcome.slug])
        response = self.client.get(url)
        self.assertContains(response, "Tilki")
        self.assertContains(response, "Sen de çöz")
        self.assertContains(response, '<meta name="robots" content="noindex, follow">')
        self.assertIn("public", response["Cache-Control"])
        self.assertFalse(response.cookies)
        self.assertContains(
            response, "<title>Tilki – Hangi hayvansın? sonucu – benkimim?</title>", html=False
        )

    def test_unknown_outcome_or_draft_quiz(self):
        url = reverse("quizzes:outcome", args=[self.quiz.slug, "yok"])
        self.assertEqual(self.client.get(url).status_code, 404)
        outcome = self.quiz.outcomes.first()
        Quiz.objects.filter(pk=self.quiz.pk).update(status=Quiz.Status.ARCHIVED)
        url = reverse("quizzes:outcome", args=[self.quiz.slug, outcome.slug])
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_share_text_has_no_answers(self):
        self.client.post(self.complete_url, answer_data(self.quiz), HTTP_ACCEPT="application/json")
        attempt = QuizAttempt.objects.get()
        html = self.client.get(reverse("quizzes:result", args=[attempt.public_id])).content.decode()
        share_attrs = " ".join(re.findall(r'data-(?:text|card-[a-z]+)="([^"]*)"', html))
        self.assertNotIn("Seçenek", share_attrs)
