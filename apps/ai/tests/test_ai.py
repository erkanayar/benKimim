"""AI personalization (docs/AI_INTEGRATION.md §8). OpenAI is always mocked here."""

import io
import json
import os
import tempfile
import uuid
from datetime import timedelta
from decimal import Decimal
from types import SimpleNamespace
from unittest import mock

import httpx2
import openai
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.exceptions import ValidationError
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.ai import prompts, quota, service
from apps.ai.admin import PromptTemplateForm
from apps.ai.models import AICacheEntry, AIQuotaCounter, AIResult, AIUsage, PromptTemplate
from apps.ai.schemas import AIPersonalization, ContentError, clean_content
from apps.catalog.models import Quiz
from apps.core.cron import cleanup
from apps.quizzes.models import QuizAttempt
from apps.quizzes.services import publish_quiz
from apps.quizzes.tests.factories import make_match_quiz
from apps.quizzes.tests.test_play import answer_data

SUMMARY = (
    "Meraklı ve hızlı düşünen yapın, verdiğin cevaplarda açıkça görülüyor. Yeni bir yere "
    "gitmek ya da bir sorunu çözmek için kenarda beklemek yerine harekete geçmeyi seviyorsun. "
    "Bu enerjin çevrendekilere de ilham veriyor."
)


def personalization(**overrides):
    data = {
        "headline": "Meraklı bir kaşif",
        "summary": SUMMARY,
        "strengths": ["Hızlı karar verirsin", "Yeniliklere açıksın"],
        "growth_areas": ["Bazen biraz yavaşlamak iyi gelir"],
        "tips": ["Haftaya yeni bir rota dene", "Bir fikrini not al"],
    }
    return AIPersonalization(**(data | overrides))


def response(parsed=None, status="completed", refusal=False, tokens=(500, 300)):
    content = [SimpleNamespace(type="refusal", refusal="no")] if refusal else []
    return SimpleNamespace(
        status=status,
        output=[SimpleNamespace(type="message", content=content)],
        output_parsed=parsed,
        usage=SimpleNamespace(input_tokens=tokens[0], output_tokens=tokens[1]),
    )


REQUEST = httpx2.Request("POST", "https://api.openai.com/v1/responses")


def status_error(cls, code):
    return cls("x", response=httpx2.Response(code, request=REQUEST), body=None)


AI_ON = {
    "AI_ENABLED": True,
    "OPENAI_API_KEY": "test-key",
    "OPENAI_MODEL": "test-model",
    "AI_PRICE_INPUT_PER_MTOK": 0.1,
    "AI_PRICE_OUTPUT_PER_MTOK": 0.4,
}


@override_settings(**AI_ON)
class AITestCase(TestCase):
    def setUp(self):
        cache.clear()
        self.quiz = make_match_quiz(title="Hangi hayvansın?")
        publish_quiz(self.quiz)
        Quiz.objects.filter(pk=self.quiz.pk).update(ai_mode=Quiz.AIMode.ENRICH)
        self.quiz.refresh_from_db()
        self.openai = mock.MagicMock()
        self.openai.responses.parse.return_value = response(personalization())
        patcher = mock.patch("apps.ai.service.get_client", return_value=self.openai)
        patcher.start()
        self.addCleanup(patcher.stop)

    def complete(self, client=None, pick=0):
        client = client or self.client
        url = reverse("quizzes:complete", args=[self.quiz.slug])
        res = client.post(url, answer_data(self.quiz, pick), HTTP_ACCEPT="application/json")
        public_id = res.json()["redirect"].rstrip("/").rsplit("/", 1)[-1]
        return QuizAttempt.objects.get(public_id=public_id)

    def ask(self, attempt, client=None):
        client = client or self.client
        return client.post(reverse("ai:personalize", args=[attempt.public_id]))


class PanelTests(AITestCase):
    def test_result_page_shows_button_without_calling_openai(self):
        attempt = self.complete()
        page = self.client.get(reverse("quizzes:result", args=[attempt.public_id]))
        self.assertContains(page, "data-ai-button")
        self.assertContains(page, "js/ai-panel.js")
        self.assertContains(page, 'name="csrfmiddlewaretoken"')  # read by ai-panel.js
        self.openai.responses.parse.assert_not_called()
        self.assertFalse(AIResult.objects.exists())

    def test_panel_comes_right_after_the_result_before_explanation_and_sharing(self):
        attempt = self.complete()
        html = self.client.get(reverse("quizzes:result", args=[attempt.public_id])).content
        html = html.decode()
        hero = html.index(attempt.outcome_snapshot["outcome"]["title"])
        panel = html.index("data-ai-panel")
        share = html.index("Sonucunu paylaş")
        self.assertLess(hero, panel)
        self.assertLess(panel, share)
        if "Bu sonuç ne anlatıyor?" in html:
            self.assertLess(panel, html.index("Bu sonuç ne anlatıyor?"))

    def test_panel_hidden_when_disabled_or_quiz_not_enriched(self):
        attempt = self.complete()
        url = reverse("quizzes:result", args=[attempt.public_id])
        with override_settings(AI_ENABLED=False):
            self.assertNotContains(self.client.get(url), "data-ai-panel")
            self.assertEqual(self.ask(attempt).status_code, 404)
        with override_settings(OPENAI_API_KEY=""):
            self.assertEqual(self.ask(attempt).status_code, 404)
        Quiz.objects.filter(pk=self.quiz.pk).update(ai_mode=Quiz.AIMode.OFF)
        self.assertNotContains(self.client.get(url), "data-ai-panel")
        self.assertEqual(self.ask(attempt).status_code, 404)
        self.openai.responses.parse.assert_not_called()

    def test_ready_comment_is_rendered_escaped(self):
        attempt = self.complete()
        AIResult.objects.create(
            attempt=attempt,
            status=AIResult.Status.DONE,
            content={**personalization().model_dump(), "headline": "<script>x</script>"},
        )
        page = self.client.get(reverse("quizzes:result", args=[attempt.public_id]))
        self.assertContains(page, "&lt;script&gt;x&lt;/script&gt;")
        self.assertNotContains(page, "<script>x</script>")
        self.assertNotContains(page, "data-ai-button")


class GenerateTests(AITestCase):
    def test_success_records_usage_cost_quota_and_cache(self):
        attempt = self.complete()
        res = self.ask(attempt)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["status"], "done")
        self.assertEqual(res.json()["content"]["headline"], "Meraklı bir kaşif")
        self.assertIn("no-store", res["Cache-Control"])

        result = attempt.ai_result
        self.assertEqual(
            (result.status, result.source, result.model), ("done", "generated", "test-model")
        )
        usage = AIUsage.objects.get()
        self.assertEqual((usage.input_tokens, usage.output_tokens, usage.status), (500, 300, "ok"))
        self.assertEqual(usage.cost_usd, Decimal("0.000170"))  # 500×0.1/1M + 300×0.4/1M
        month = AIQuotaCounter.objects.get(scope__startswith="global:month:")
        self.assertEqual((month.count, month.cost_usd), (1, Decimal("0.000170")))
        self.assertEqual(AIQuotaCounter.objects.filter(count=1).count(), 4)
        self.assertEqual(AICacheEntry.objects.count(), 1)

    def test_same_attempt_is_idempotent(self):
        attempt = self.complete()
        self.ask(attempt)
        res = self.ask(attempt)
        self.assertEqual(res.json()["status"], "done")
        self.assertEqual(self.openai.responses.parse.call_count, 1)
        self.assertEqual(AIUsage.objects.count(), 1)

    def test_same_answers_come_from_shared_cache(self):
        self.ask(self.complete())
        other = Client(REMOTE_ADDR="10.0.0.9")
        attempt = self.complete(client=other)
        res = self.ask(attempt, client=other)
        self.assertEqual(res.json()["status"], "done")
        self.assertEqual(self.openai.responses.parse.call_count, 1)
        self.assertEqual(attempt.ai_result.source, "cache")
        self.assertEqual(AICacheEntry.objects.get().hit_count, 1)
        self.assertEqual(AIUsage.objects.count(), 1)
        self.assertFalse(AIQuotaCounter.objects.filter(scope__contains="10.0.0.9").exists())
        self.assertEqual(AIQuotaCounter.objects.get(scope__startswith="global:day").count, 1)

    def test_new_quiz_version_or_prompt_changes_the_cache_key(self):
        attempt = self.complete()
        template = prompts.active_template(self.quiz)
        key = service.cache_key(attempt, template, "test-model")
        PromptTemplate.objects.create(
            system_prompt="s", user_prompt_template="{answers}", quiz=self.quiz
        )
        self.assertNotEqual(
            key, service.cache_key(attempt, prompts.active_template(self.quiz), "test-model")
        )
        self.assertNotEqual(key, service.cache_key(attempt, template, "other-model"))

    def test_fresh_pending_returns_202_and_stale_pending_is_retried(self):
        attempt = self.complete()
        AIResult.objects.create(attempt=attempt)
        res = self.ask(attempt)
        self.assertEqual((res.status_code, res.json()["status"]), (202, "pending"))
        self.openai.responses.parse.assert_not_called()
        AIResult.objects.filter(attempt=attempt).update(
            updated_at=timezone.now() - timedelta(minutes=5)
        )
        self.assertEqual(self.ask(attempt).json()["status"], "done")

    @override_settings(AI_CLIENT_DAILY_LIMIT=1, AI_SESSION_DAILY_LIMIT=1)
    def test_failed_call_gives_the_daily_slot_back(self):
        attempt = self.complete()
        self.openai.responses.parse.side_effect = openai.APITimeoutError(request=REQUEST)
        self.assertEqual(self.ask(attempt).json()["reason"], "error")
        self.openai.responses.parse.side_effect = None
        self.assertEqual(self.ask(attempt).json()["status"], "done")  # not "quota"
        day = AIQuotaCounter.objects.get(scope__startswith="global:day").count
        self.assertEqual(day, 2)  # the global day count keeps both calls

    def test_failed_result_can_be_retried(self):
        attempt = self.complete()
        self.openai.responses.parse.side_effect = openai.APITimeoutError(request=REQUEST)
        self.assertEqual(self.ask(attempt).json()["reason"], "error")
        self.openai.responses.parse.side_effect = None
        self.assertEqual(self.ask(attempt).json()["status"], "done")


class FailureTests(AITestCase):
    def assertFailed(self, code, calls=1):
        attempt = self.complete()
        res = self.ask(attempt)
        self.assertEqual(res.status_code, 200)
        body = res.json()
        self.assertEqual((body["status"], body["reason"]), ("unavailable", "error"))
        self.assertIn("hazırlanamadı", body["message"])
        attempt.ai_result.refresh_from_db()
        self.assertEqual((attempt.ai_result.status, attempt.ai_result.error_code), ("failed", code))
        self.assertEqual(self.openai.responses.parse.call_count, calls)
        self.assertFalse(AICacheEntry.objects.exists())
        self.assertEqual(AIUsage.objects.get().status, code)

    def test_refusal(self):
        self.openai.responses.parse.return_value = response(personalization(), refusal=True)
        self.assertFailed("refusal")

    def test_incomplete(self):
        self.openai.responses.parse.return_value = response(None, status="incomplete")
        self.assertFailed("incomplete")

    def test_missing_parsed_output(self):
        self.openai.responses.parse.return_value = response(None)
        self.assertFailed("validation")

    def test_business_rules(self):
        self.openai.responses.parse.return_value = response(personalization(summary="Kısa."))
        self.assertFailed("validation_summary")

    def test_timeout_is_not_retried(self):
        self.openai.responses.parse.side_effect = openai.APITimeoutError(request=REQUEST)
        self.assertFailed("timeout")

    def test_rate_limit_is_not_retried(self):
        self.openai.responses.parse.side_effect = status_error(openai.RateLimitError, 429)
        self.assertFailed("rate_limited")

    def test_bad_request(self):
        self.openai.responses.parse.side_effect = status_error(openai.BadRequestError, 400)
        self.assertFailed("http_400")

    def test_expired_key_pauses_calls_and_keeps_the_result(self):
        self.openai.responses.parse.side_effect = status_error(openai.AuthenticationError, 401)
        with self.assertLogs("apps.ai.service", "ERROR") as logs:
            self.assertFailed("auth")
        self.assertIn("rejected the API key", logs.output[0])
        # Next person within the pause: no OpenAI call, no usage row, normal result kept.
        other = Client()
        attempt = self.complete(client=other, pick=1)
        body = self.ask(attempt, client=other).json()
        self.assertEqual((body["status"], body["reason"]), ("unavailable", "error"))
        attempt.ai_result.refresh_from_db()
        self.assertEqual(attempt.ai_result.error_code, "auth_paused")
        self.assertEqual(self.openai.responses.parse.call_count, 1)
        self.assertEqual(AIUsage.objects.count(), 1)
        page = other.get(reverse("quizzes:result", args=[attempt.public_id]))
        self.assertContains(page, attempt.outcome_snapshot["outcome"]["title"])
        # After the pause OpenAI is tried again.
        cache.delete(service.AUTH_PAUSE_CACHE_KEY)
        self.openai.responses.parse.side_effect = None
        self.assertEqual(self.ask(attempt, client=other).json()["status"], "done")

    def test_network_error_is_retried_once(self):
        self.openai.responses.parse.side_effect = openai.APIConnectionError(request=REQUEST)
        self.assertFailed("network", calls=2)

    def test_server_error_then_success(self):
        self.openai.responses.parse.side_effect = [
            status_error(openai.InternalServerError, 500),
            response(personalization()),
        ]
        attempt = self.complete()
        self.assertEqual(self.ask(attempt).json()["status"], "done")
        self.assertEqual(self.openai.responses.parse.call_count, 2)


class QuotaTests(AITestCase):
    def assertQuota(self, scope_name):
        attempt = self.complete()
        body = self.ask(attempt).json()
        self.assertEqual((body["status"], body["reason"]), ("unavailable", "quota"))
        self.assertIn("yarın", body["message"])
        self.assertEqual(attempt.ai_result.status, "skipped_quota")
        self.assertEqual(attempt.ai_result.error_code, scope_name)
        self.openai.responses.parse.assert_not_called()

    @override_settings(AI_DAILY_REQUEST_LIMIT=0)
    def test_global_daily_limit(self):
        self.assertQuota("global_day")

    @override_settings(AI_CLIENT_DAILY_LIMIT=0)
    def test_client_daily_limit(self):
        self.assertQuota("client_day")

    @override_settings(AI_SESSION_DAILY_LIMIT=0)
    def test_session_daily_limit(self):
        self.assertQuota("session_day")

    def test_monthly_budget(self):
        AIQuotaCounter.objects.create(
            scope=f"global:month:{timezone.localdate():%Y-%m}", cost_usd=Decimal("1.00")
        )
        self.assertQuota("global_month")

    @override_settings(AI_CLIENT_DAILY_LIMIT=1)
    def test_client_limit_counts_generations_across_attempts(self):
        self.assertEqual(self.ask(self.complete(pick=0)).json()["status"], "done")
        body = self.ask(self.complete(pick=1)).json()  # different answers: no cache hit
        self.assertEqual(body["reason"], "quota")
        self.assertEqual(self.openai.responses.parse.call_count, 1)

    @override_settings(AI_DAILY_REQUEST_LIMIT=1)
    def test_reserve_checks_and_takes_the_slot_in_one_step(self):
        """A refused reservation takes nothing, so the limit is never overshot."""
        self.assertIsNone(quota.reserve("a", "s1"))
        self.assertEqual(quota.reserve("b", "s2"), "global_day")
        day = f"global:day:{timezone.localdate().isoformat()}"
        self.assertEqual(AIQuotaCounter.objects.get(scope=day).count, 1)
        client_b = quota.scopes("b", "s2")["client_day"]
        self.assertEqual(AIQuotaCounter.objects.get(scope=client_b).count, 0)

    @override_settings(AI_CLIENT_DAILY_LIMIT=0)
    def test_cache_hits_ignore_quota(self):
        with override_settings(AI_CLIENT_DAILY_LIMIT=2):
            self.ask(self.complete())
        other = Client(REMOTE_ADDR="10.0.0.9")
        self.assertEqual(
            self.ask(self.complete(client=other), client=other).json()["status"], "done"
        )


class AccessTests(AITestCase):
    def test_other_session_or_unknown_id_is_404(self):
        attempt = self.complete()
        self.assertEqual(self.ask(attempt, client=Client()).status_code, 404)
        missing = self.client.post(reverse("ai:personalize", args=[uuid.uuid4()]))
        self.assertEqual(missing.status_code, 404)
        self.openai.responses.parse.assert_not_called()

    def test_csrf_and_post_only(self):
        attempt = self.complete()
        strict = Client(enforce_csrf_checks=True)
        strict.cookies = self.client.cookies
        self.assertEqual(self.ask(attempt, client=strict).status_code, 403)
        url = reverse("ai:personalize", args=[attempt.public_id])
        self.assertEqual(self.client.get(url).status_code, 405)

    @override_settings(AI_CLIENT_DAILY_LIMIT=100)
    def test_endpoint_rate_limit(self):
        attempt = self.complete()
        with mock.patch("apps.ai.views.hit_rate_limit", return_value=True):
            res = self.ask(attempt)
        self.assertEqual(res.status_code, 429)
        self.assertEqual(res.json()["reason"], "busy")

    def test_prompt_contains_no_personal_data(self):
        user = get_user_model().objects.create_user("ayse", "ayse@example.com", "pw-12345!x")
        self.client.force_login(user)
        attempt = self.complete()
        QuizAttempt.objects.filter(pk=attempt.pk).update(user=user)
        self.ask(attempt)
        kwargs = self.openai.responses.parse.call_args.kwargs
        text = kwargs["instructions"] + kwargs["input"]
        attempt.refresh_from_db()
        for secret in (
            str(attempt.public_id),
            attempt.client_key,
            self.client.session.session_key,
            "127.0.0.1",
            "ayse",
            "@",
        ):
            self.assertNotIn(secret, text)
        self.assertIn("Hangi hayvansın?", text)
        self.assertIn(attempt.answers[0]["option"], text)
        self.assertIs(kwargs["store"], False)
        self.assertNotIn("user", kwargs)
        self.assertNotIn("reasoning", kwargs)

    @override_settings(AI_REASONING_EFFORT="minimal")
    def test_reasoning_effort_is_passed_when_set(self):
        self.ask(self.complete())
        kwargs = self.openai.responses.parse.call_args.kwargs
        self.assertEqual(kwargs["reasoning"], {"effort": "minimal"})
        self.assertEqual(kwargs["max_output_tokens"], 450)


class ContentRuleTests(TestCase):
    def test_limits_and_forbidden_words(self):
        self.assertEqual(clean_content(personalization())["tips"][0], "Haftaya yeni bir rota dene")
        cases = {
            "headline": personalization(headline="x" * 91),
            "strengths": personalization(strengths=[]),
            "tips": personalization(tips=["a" * 141, "b"]),
            "forbidden": personalization(summary=SUMMARY + " Bu bir teşhis değildir."),
        }
        for code, parsed in cases.items():
            with self.subTest(code=code), self.assertRaisesMessage(ContentError, code):
                clean_content(parsed)


class PromptTemplateTests(TestCase):
    def test_validate_template(self):
        prompts.validate_template(prompts.DEFAULT_USER_TEMPLATE)
        for bad in ("{unknown}", "{answers.__class__}", "{answers!r}", "{answers:>99}", "{}", "{"):
            with self.subTest(bad=bad), self.assertRaises(ValidationError):
                prompts.validate_template(bad)

    def test_version_grows_on_every_save(self):
        row = PromptTemplate.objects.create(system_prompt="s", user_prompt_template="{answers}")
        self.assertEqual(row.version, 1)
        row.save()
        row.save()
        self.assertEqual(row.version, 3)

    def test_active_template_prefers_quiz_then_default_then_builtin(self):
        quiz = make_match_quiz()
        self.assertEqual(prompts.active_template(quiz), prompts.DEFAULT_TEMPLATE)
        default = PromptTemplate.objects.create(system_prompt="d", user_prompt_template="{answers}")
        self.assertEqual(prompts.active_template(quiz).template_id, default.pk)
        own = PromptTemplate.objects.create(
            system_prompt="o", user_prompt_template="{answers}", quiz=quiz
        )
        self.assertEqual(prompts.active_template(quiz).template_id, own.pk)
        PromptTemplate.objects.filter(pk=own.pk).update(is_active=False)
        self.assertEqual(prompts.active_template(quiz).template_id, default.pk)

    def test_admin_form_rules(self):
        PromptTemplate.objects.create(system_prompt="d", user_prompt_template="{answers}")
        data = {
            "system_prompt": "s",
            "user_prompt_template": "{answers}",
            "max_output_tokens": 450,
            "is_active": True,
        }
        form = PromptTemplateForm(data=data)
        self.assertFalse(form.is_valid())  # second active default
        form = PromptTemplateForm(
            data=data | {"is_active": False, "user_prompt_template": "{email}"}
        )
        self.assertIn("user_prompt_template", form.errors)
        form = PromptTemplateForm(data=data | {"is_active": False, "max_output_tokens": 5000})
        self.assertIn("max_output_tokens", form.errors)

    def test_prompt_data_is_bounded(self):
        answers = [{"question": "S" * 500, "option": "C" * 500}] * 50
        data = prompts.prompt_data("T", {"outcome": {"title": "O"}, "traits": []}, answers)
        self.assertLessEqual(len(data["answers"]), prompts.MAX_ANSWERS_CHARS)
        self.assertEqual(data["trait_profile"], "-")


@override_settings(**AI_ON)
class AdminAndCronTests(TestCase):
    def test_usage_stats_page(self):
        admin = get_user_model().objects.create_superuser("admin", "a@example.com", "pw-12345!")
        self.client.force_login(admin)
        quiz = make_match_quiz()
        AIUsage.objects.create(
            quiz=quiz, model="m", input_tokens=10, output_tokens=5, cost_usd=1, status="ok"
        )
        page = self.client.get(reverse("admin:ai_aiusage_changelist"))
        self.assertContains(page, "Bu ay")
        self.assertContains(page, "AI açık")
        new = self.client.get(reverse("admin:ai_prompttemplate_add"))
        self.assertContains(new, "benkimim?")  # starts from the built-in prompt

    def test_cron_removes_old_ai_rows(self):
        quiz = make_match_quiz()
        old = timezone.now() - timedelta(days=500)
        entry = AICacheEntry.objects.create(cache_key="a" * 64, quiz=quiz, content={})
        AICacheEntry.objects.create(cache_key="b" * 64, quiz=quiz, content={})
        AICacheEntry.objects.filter(pk=entry.pk).update(last_used_at=old)
        usage = AIUsage.objects.create(quiz=quiz, model="m", cost_usd=0, status="ok")
        AIUsage.objects.filter(pk=usage.pk).update(created_at=old)
        counter = AIQuotaCounter.objects.create(scope="global:day:2020-01-01")
        AIQuotaCounter.objects.filter(pk=counter.pk).update(updated_at=old)
        result = cleanup()
        self.assertEqual((result["ai_cache"], result["ai_usage"], result["ai_quota"]), (1, 1, 1))
        self.assertEqual(AICacheEntry.objects.count(), 1)


@override_settings(**AI_ON)
class CompareCommandTests(TestCase):
    def test_needs_confirm_and_reports_without_saving(self):
        from django.core.management import CommandError, call_command

        quiz = make_match_quiz(title="Hangi hayvansın?")
        publish_quiz(quiz)
        quiz.refresh_from_db()
        with self.assertRaises(CommandError):
            call_command("ai_compare", quiz=quiz.slug, models="m", out="x.json")
        fake = mock.MagicMock()
        fake.responses.parse.return_value = response(personalization())
        out = io.StringIO()
        with (
            mock.patch("apps.ai.service.get_client", return_value=fake),
            tempfile.TemporaryDirectory() as tmp,
        ):
            path = os.path.join(tmp, "compare.json")
            call_command(
                "ai_compare",
                quiz=quiz.slug,
                models="a,b",
                samples=3,
                out=path,
                price=["a=0.1:0.4"],
                effort=["a=none"],
                confirm=True,
                stdout=out,
            )
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        self.assertEqual(fake.responses.parse.call_count, 6)
        efforts = [c.kwargs.get("reasoning") for c in fake.responses.parse.call_args_list]
        self.assertEqual(efforts, [{"effort": "none"}] * 3 + [None] * 3)
        self.assertEqual([r["model"] for r in data["report"]], ["a", "b"])
        self.assertEqual(data["report"][0]["cost_per_comment_usd"], "0.000170")
        self.assertEqual(len(data["replies"]), 6)
        self.assertFalse(AIResult.objects.exists() or AIUsage.objects.exists())


class KeyExpiryTests(TestCase):
    def setUp(self):
        admin = get_user_model().objects.create_superuser("admin", "a@example.com", "pw-12345!")
        self.client.force_login(admin)

    def expires_in(self, days):
        return override_settings(
            OPENAI_KEY_EXPIRES_AT=(timezone.localdate() + timedelta(days=days)).isoformat()
        )

    def test_banner_on_every_admin_page_from_seven_days(self):
        index = reverse("admin:index")
        with self.expires_in(8):
            self.assertNotContains(self.client.get(index), "OpenAI API anahtarının")
        with self.expires_in(7):
            self.assertContains(self.client.get(index), "dolmasına 7 gün kaldı")
            quizzes = self.client.get(reverse("admin:catalog_quiz_changelist"))
            self.assertContains(quizzes, "dolmasına 7 gün kaldı")
        with self.expires_in(0):
            self.assertContains(self.client.get(index), "bugün doluyor")
        with self.expires_in(-1):
            self.assertContains(self.client.get(index), "süresi doldu")

    def test_banner_when_openai_rejected_the_key_in_last_day(self):
        index = reverse("admin:index")
        usage = AIUsage.objects.create(model="m", cost_usd=0, status="auth")
        with override_settings(OPENAI_KEY_EXPIRES_AT=None):
            self.assertContains(self.client.get(index), "anahtarını reddetti (401)")
            AIUsage.objects.filter(pk=usage.pk).update(
                created_at=timezone.now() - timedelta(hours=25)
            )
            self.assertNotContains(self.client.get(index), "reddetti")

    def test_banner_when_ai_is_on_without_prices(self):
        index = reverse("admin:index")
        no_prices = {**AI_ON, "AI_PRICE_INPUT_PER_MTOK": 0, "AI_PRICE_OUTPUT_PER_MTOK": 0}
        with override_settings(**no_prices, OPENAI_KEY_EXPIRES_AT=None):
            self.assertContains(self.client.get(index), "AI_PRICE_INPUT_PER_MTOK ve")
        with override_settings(**AI_ON, OPENAI_KEY_EXPIRES_AT=None):
            self.assertNotContains(self.client.get(index), "AI_PRICE_INPUT_PER_MTOK ve")
        with override_settings(
            AI_ENABLED=False,
            AI_PRICE_INPUT_PER_MTOK=0,
            AI_PRICE_OUTPUT_PER_MTOK=0,
            OPENAI_KEY_EXPIRES_AT=None,
        ):
            self.assertNotContains(self.client.get(index), "AI_PRICE_INPUT_PER_MTOK ve")

    def test_usage_page_always_shows_days_left(self):
        url = reverse("admin:ai_aiusage_changelist")
        with self.expires_in(30):
            self.assertContains(self.client.get(url), "bitmesine 30 gün var")
        with override_settings(OPENAI_KEY_EXPIRES_AT=None):
            self.assertContains(self.client.get(url), "bitiş tarihi ayarlı değil")
        with override_settings(OPENAI_KEY_EXPIRES_AT="yanlış"):
            self.assertContains(self.client.get(url), "bitiş tarihi ayarlı değil")
