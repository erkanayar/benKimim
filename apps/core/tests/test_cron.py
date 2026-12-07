from datetime import timedelta

from axes.models import AccessAttempt
from django.contrib.auth import get_user_model
from django.contrib.sessions.backends.db import SessionStore
from django.contrib.sessions.models import Session
from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import Profile
from apps.core.clients import client_key
from apps.quizzes.models import QuizAttempt
from apps.quizzes.tests.factories import make_match_quiz


class CronCleanupTests(TestCase):
    url = "/internal/cron/cleanup/"

    def setUp(self):
        quiz = make_match_quiz()
        now = timezone.now()
        base = {"quiz": quiz, "quiz_version": 1, "answers_hash": "x" * 64}
        self.expired = QuizAttempt.objects.create(expires_at=now - timedelta(minutes=1), **base)
        self.fresh = QuizAttempt.objects.create(expires_at=now + timedelta(days=1), **base)
        member = get_user_model().objects.create_user("uye", password="x-Strong-Pass-1")
        self.member = QuizAttempt.objects.create(user=member, expires_at=None, **base)
        old_session = SessionStore()
        old_session.create()
        Session.objects.filter(pk=old_session.session_key).update(
            expire_date=now - timedelta(days=1)
        )
        lockout = AccessAttempt.objects.create(
            username="admin", ip_address="10.0.0.1", failures_since_start=5
        )
        # attempt_time is auto_now_add; move it past the 1 hour cool-off.
        AccessAttempt.objects.filter(pk=lockout.pk).update(attempt_time=now - timedelta(hours=2))
        # Sign-ups: only a never-verified, non-staff member older than 7 days goes.
        users = get_user_model().objects
        old = now - timedelta(days=8)
        for name, staff, recent, profile in (
            ("eski", False, False, True),
            ("yeni", False, True, True),
            ("personel", True, False, True),
            ("profilsiz", False, False, False),
        ):
            user = users.create_user(name, password="x-Strong-Pass-1", is_active=False)
            users.filter(pk=user.pk).update(is_staff=staff, date_joined=now if recent else old)
            if profile:
                Profile.objects.create(user=user, age_confirmed_at=now, terms_accepted_at=now)

    def test_requires_bearer_secret(self):
        self.assertEqual(self.client.get(self.url).status_code, 404)
        wrong = self.client.get(self.url, HTTP_AUTHORIZATION="Bearer yanlis")
        self.assertEqual(wrong.status_code, 404)
        self.assertEqual(QuizAttempt.objects.count(), 3)

    @override_settings(CRON_SECRET="")
    def test_disabled_without_secret(self):
        response = self.client.get(self.url, HTTP_AUTHORIZATION="Bearer ")
        self.assertEqual(response.status_code, 404)

    def test_cleanup(self):
        response = self.client.get(self.url, HTTP_AUTHORIZATION="Bearer test-cron-secret")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "attempts": 1,
                "sessions": 1,
                "axes_attempts": 1,
                "ai_cache": 0,
                "ai_usage": 0,
                "ai_quota": 0,
                "unverified_users": 1,
            },
        )
        self.assertQuerySetEqual(
            get_user_model().objects.filter(is_active=False).order_by("username"),
            ["personel", "profilsiz", "yeni"],
            transform=str,
        )
        self.assertQuerySetEqual(QuizAttempt.objects.order_by("pk"), [self.fresh, self.member])
        self.assertIn("no-store", response["Cache-Control"])

    def test_post_without_csrf_token_is_accepted(self):
        client = self.client_class(enforce_csrf_checks=True)
        response = client.post(self.url, HTTP_AUTHORIZATION="Bearer test-cron-secret")
        self.assertEqual(response.status_code, 200)

    def test_url_name(self):
        self.assertEqual(reverse("core:cron_cleanup"), self.url)


class ClientKeyTests(TestCase):
    def test_key_is_hmac_and_daily(self):
        request = RequestFactory().get("/", REMOTE_ADDR="203.0.113.7")
        key = client_key(request)
        self.assertRegex(key, r"^[0-9a-f]{64}$")
        self.assertNotIn("203.0.113.7", key)
        self.assertEqual(key, client_key(request))
        other = RequestFactory().get("/", REMOTE_ADDR="203.0.113.8")
        self.assertNotEqual(key, client_key(other))
        with override_settings(CLIENT_KEY_SALT="baska-tuz"):
            self.assertNotEqual(key, client_key(request))
