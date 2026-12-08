import base64
import re
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core import mail, signing
from django.core.cache import cache
from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.accounts import services
from apps.accounts.models import Favorite, Profile
from apps.ai import quota
from apps.ai.models import AIResult
from apps.catalog.models import Quiz
from apps.pages.models import LegalPage
from apps.quizzes.models import QuizAttempt
from apps.quizzes.services import publish_quiz
from apps.quizzes.tests.factories import make_match_quiz

User = get_user_model()
PASSWORD = "kuzu-Gibi-Parola-42"


def signup_data(**overrides):
    data = {
        "username": "ayse",
        "email": "Ayse@Example.com",
        "password1": PASSWORD,
        "password2": PASSWORD,
        "terms_accepted": "on",
        "website": "",
    }
    data.update(overrides)
    return data


def make_member(username="uye", email="uye@example.com", **extra):
    user = User.objects.create_user(username, email=email, password=PASSWORD, **extra)
    now = timezone.now()
    Profile.objects.create(
        user=user, age_confirmed_at=now, terms_accepted_at=now, email_verified_at=now
    )
    return user


def link_from(message) -> str:
    return path_of(re.search(r"https?://\S+", message.body).group(0))


def path_of(url: str) -> str:
    return re.sub(r"^https?://[^/]+", "", url)


class AccountsTestCase(TestCase):
    def setUp(self):
        cache.clear()  # rate limits live in the cache

    def make_quiz(self, **kwargs):
        quiz = make_match_quiz(**kwargs)
        publish_quiz(quiz)
        quiz.refresh_from_db()
        return quiz

    def solve(self, quiz):
        data = {"version": quiz.version}
        for question in quiz.questions.order_by("order"):
            data[f"q{question.id}"] = question.options.order_by("order")[0].id
        response = self.client.post(
            reverse("quizzes:complete", args=[quiz.slug]), data, HTTP_ACCEPT="application/json"
        )
        self.assertEqual(response.status_code, 200)
        return QuizAttempt.objects.latest("created_at")


class SignupTests(AccountsTestCase):
    url = reverse("accounts:signup")

    def test_signup_creates_inactive_member_and_sends_link(self):
        response = self.client.post(self.url, signup_data())
        self.assertRedirects(response, reverse("accounts:signup_done"))
        user = User.objects.get(username="ayse")
        self.assertFalse(user.is_active)
        self.assertEqual(user.email, "ayse@example.com")  # normalized
        self.assertIsNone(user.profile.email_verified_at)
        self.assertIsNotNone(user.profile.age_confirmed_at)
        terms = LegalPage.objects.get(kind=LegalPage.Kind.TERMS)
        self.assertEqual(user.profile.terms_version, terms.last_updated)  # accepted version
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["ayse@example.com"])
        self.assertIn("/kayit/dogrula/", mail.outbox[0].body)
        self.assertIn("http://localhost:8000/kayit/dogrula/", mail.outbox[0].body)  # SITE_URL

    def test_terms_box_is_required(self):
        data = signup_data()
        del data["terms_accepted"]
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.exists())
        self.assertContains(response, "aria-invalid", count=1)

    def test_single_terms_box_and_legal_links(self):
        response = self.client.get(self.url)
        self.assertNotContains(response, 'name="age_confirmed"')
        self.assertNotContains(response, "13 yaşından")  # the age rule lives in the Terms
        self.assertContains(response, 'type="checkbox"', count=1)
        self.assertContains(response, "'nı okudum ve kabul ediyorum.")
        for name in ("pages:terms", "pages:privacy", "pages:kvkk"):
            self.assertContains(response, f'href="{reverse(name)}" target="_blank" rel="noopener"')
        self.assertContains(response, "js/signup.js")

    def test_weak_password_is_rejected_with_plain_help_text(self):
        response = self.client.post(self.url, signup_data(password1="123", password2="123"))
        self.assertFalse(User.objects.exists())
        self.assertNotContains(response, "<ul><li>")  # Django's HTML help is not rendered
        self.assertContains(response, "Parolanız")

    def test_honeypot_creates_nothing(self):
        response = self.client.post(self.url, signup_data(website="http://spam"))
        self.assertRedirects(response, reverse("accounts:signup_done"))
        self.assertFalse(User.objects.exists())
        self.assertEqual(mail.outbox, [])

    def test_existing_email_gets_a_notice_and_same_response(self):
        make_member(email="ayse@example.com")
        response = self.client.post(self.url, signup_data(email="AYSE@example.com"))
        self.assertRedirects(response, reverse("accounts:signup_done"))
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("zaten bir hesap var", mail.outbox[0].body)

    def test_never_verified_signup_is_replaced_by_a_new_one(self):
        """A stranger's unverified sign-up with my address must not become my account."""
        self.client.post(
            self.url,
            signup_data(
                username="yabanci", password1="Baska-Parola-77", password2="Baska-Parola-77"
            ),
        )
        self.assertTrue(User.objects.filter(username="yabanci").exists())
        cache.clear()
        response = self.client.post(self.url, signup_data(username="ayse"))
        self.assertRedirects(response, reverse("accounts:signup_done"))
        self.assertFalse(User.objects.filter(username="yabanci").exists())
        user = User.objects.get(username="ayse")
        self.assertFalse(user.is_active)
        self.assertTrue(user.check_password(PASSWORD))
        self.assertIn("/kayit/dogrula/", mail.outbox[-1].body)
        stale = link_from(mail.outbox[0])
        self.assertEqual(self.client.get(stale).status_code, 400)  # old link is dead

    def test_verified_member_is_never_replaced(self):
        make_member(email="ayse@example.com", is_active=False)  # e.g. deactivated by admin
        self.client.post(self.url, signup_data())
        self.assertEqual(User.objects.count(), 1)
        self.assertIn("zaten bir hesap var", mail.outbox[0].body)

    def test_rate_limited(self):
        for index in range(5):
            self.client.post(self.url, signup_data(username=f"u{index}", email=f"{index}@e.com"))
        response = self.client.post(self.url, signup_data(username="son", email="son@e.com"))
        self.assertEqual(response.status_code, 429)
        self.assertFalse(User.objects.filter(username="son").exists())

    def test_email_is_unique_case_insensitively_in_the_database(self):
        make_member(email="ayni@example.com")
        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user("ikinci", email="AYNI@example.com")

    def test_page_is_private(self):
        response = self.client.get(self.url)
        self.assertIn("no-cache", response["Cache-Control"])
        self.assertContains(response, 'content="noindex')

    @override_settings(ACCOUNTS_ENABLED=False)
    def test_closed_without_email_setup(self):
        response = self.client.post(self.url, signup_data())
        self.assertEqual(response.status_code, 503)
        self.assertFalse(User.objects.exists())
        self.assertEqual(self.client.get(reverse("accounts:login")).status_code, 503)


class VerificationTests(AccountsTestCase):
    def signup(self):
        self.client.post(reverse("accounts:signup"), signup_data())
        return link_from(mail.outbox[-1])

    def test_get_does_not_activate_post_does_and_logs_in(self):
        link = self.signup()
        self.assertEqual(self.client.get(link).status_code, 200)
        self.assertFalse(User.objects.get().is_active)
        response = self.client.post(link)
        self.assertRedirects(response, reverse("accounts:history"))
        user = User.objects.get()
        self.assertTrue(user.is_active)
        self.assertIsNotNone(user.profile.email_verified_at)
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_link_works_once(self):
        link = self.signup()
        self.client.post(link)
        self.client.logout()
        self.assertEqual(self.client.post(link).status_code, 400)

    def test_bad_link(self):
        bad = reverse("accounts:verify", args=["MQ", "yanlis-token"])
        self.assertEqual(self.client.get(bad).status_code, 400)

    def test_verification_claims_guest_results(self):
        quiz = self.make_quiz()
        attempt = self.solve(quiz)
        link = self.signup()
        self.client.post(link)
        attempt.refresh_from_db()
        self.assertEqual(attempt.user, User.objects.get())
        self.assertIsNone(attempt.expires_at)

    def test_resend_only_for_unverified(self):
        self.signup()
        make_member(email="dogrulanmis@example.com")
        mail.outbox.clear()
        url = reverse("accounts:resend")
        for email in ("ayse@example.com", "dogrulanmis@example.com", "yok@example.com"):
            response = self.client.post(url, {"email": email})
            self.assertRedirects(response, reverse("accounts:signup_done"))
        self.assertEqual([message.to for message in mail.outbox], [["ayse@example.com"]])

    def test_unverified_member_gets_a_clear_login_message(self):
        self.signup()
        response = self.client.post(
            reverse("accounts:login"), {"username": "ayse", "password": PASSWORD}
        )
        self.assertContains(response, "Hesabın henüz doğrulanmadı")
        self.assertContains(response, reverse("accounts:resend"))
        self.assertNotIn("_auth_user_id", self.client.session)


class LoginTests(AccountsTestCase):
    url = reverse("accounts:login")

    def setUp(self):
        super().setUp()
        self.user = make_member()

    def test_login_with_username_or_email(self):
        for name in ("uye", "UYE@example.com"):
            response = self.client.post(self.url, {"username": name, "password": PASSWORD})
            self.assertRedirects(response, reverse("accounts:history"))
            self.client.logout()

    def test_wrong_password(self):
        response = self.client.post(self.url, {"username": "uye", "password": "yanlis"})
        self.assertContains(response, "hatalı")

    def test_lockout_after_five_failures(self):
        for _ in range(5):
            self.client.post(self.url, {"username": "uye", "password": "yanlis"})
        response = self.client.post(self.url, {"username": "uye", "password": PASSWORD})
        self.assertEqual(response.status_code, 429)
        self.assertContains(response, "Çok fazla hatalı giriş", status_code=429)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_claims_guest_results_and_keeps_next(self):
        quiz = self.make_quiz()
        attempt = self.solve(quiz)
        result_url = reverse("quizzes:result", args=[attempt.public_id])
        response = self.client.post(
            self.url, {"username": "uye", "password": PASSWORD, "next": result_url}
        )
        self.assertRedirects(response, result_url)
        attempt.refresh_from_db()
        self.assertEqual(attempt.user, self.user)
        self.assertIsNone(attempt.expires_at)
        history = self.client.get(reverse("accounts:history"))
        self.assertContains(history, "1 sonuç hesabına eklendi")
        again = self.client.get(reverse("accounts:history"))
        self.assertNotContains(again, "hesabına eklendi")

    def test_external_next_is_ignored(self):
        response = self.client.post(
            self.url, {"username": "uye", "password": PASSWORD, "next": "https://kotu.example/"}
        )
        self.assertRedirects(response, reverse("accounts:history"))

    def test_logout_get_only_confirms(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("accounts:logout"))
        self.assertContains(response, "emin misin")
        self.assertContains(response, "csrfmiddlewaretoken")
        self.assertIn("_auth_user_id", self.client.session)
        self.client.post(reverse("accounts:logout"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout_get_when_logged_out_goes_home(self):
        response = self.client.get(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("catalog:home"), fetch_redirect_response=False)

    def test_navbar_profile_menu_lists_account_links(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertContains(response, "data-nav-menu")
        for name in ("accounts:history", "accounts:favorites", "accounts:logout"):
            self.assertContains(response, f'href="{reverse(name)}"')
        self.assertNotContains(response, "csrfmiddlewaretoken")

    def test_navbar_ships_guest_menu_and_hidden_member_menu(self):
        response = self.client.get(reverse("catalog:home"))
        html = response.content.decode()
        guest = html[html.index("data-nav-guest") : html.index("data-nav-member")]
        self.assertIn(f'href="{reverse("accounts:login")}"', guest)
        self.assertIn(f'href="{reverse("accounts:signup")}"', guest)
        self.assertNotIn(reverse("accounts:logout"), guest)
        self.assertContains(response, "data-nav-member hidden")


class MemberHintCookieTests(AccountsTestCase):
    cookie = "bk_member"

    def setUp(self):
        super().setUp()
        self.user = make_member()

    def test_login_sets_hint_and_logout_clears_it(self):
        response = self.client.post(
            reverse("accounts:login"), {"username": "uye", "password": PASSWORD}
        )
        hint = response.cookies[self.cookie]
        self.assertEqual(hint.value, "1")
        self.assertFalse(hint["httponly"])
        self.assertEqual(hint["samesite"], "Lax")
        response = self.client.post(reverse("accounts:logout"))
        self.assertEqual(response.cookies[self.cookie].value, "")
        self.assertEqual(response.cookies[self.cookie]["max-age"], 0)

    def test_failed_login_sets_no_hint(self):
        response = self.client.post(
            reverse("accounts:login"), {"username": "uye", "password": "yanlis"}
        )
        self.assertNotIn(self.cookie, response.cookies)

    def test_stale_hint_is_cleared_on_a_private_page(self):
        self.client.cookies[self.cookie] = "1"
        response = self.client.get(reverse("accounts:login"))
        self.assertEqual(response.cookies[self.cookie]["max-age"], 0)

    def test_public_cached_pages_never_set_cookies(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("catalog:home"))
        self.assertIn("public", response["Cache-Control"])
        self.assertNotIn(self.cookie, response.cookies)
        self.client.logout()
        self.client.cookies[self.cookie] = "1"  # stale hint on a cached page: left alone
        response = self.client.get(reverse("catalog:home"))
        self.assertNotIn(self.cookie, response.cookies)

    def test_member_without_hint_gets_it_on_an_account_page(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("accounts:history"))
        self.assertEqual(response.cookies[self.cookie].value, "1")
        response = self.client.get(reverse("accounts:history"))
        self.assertNotIn(self.cookie, response.cookies)  # already in step: no rewrite


class PasswordResetTests(AccountsTestCase):
    def test_reset_flow(self):
        make_member()
        response = self.client.post(
            reverse("accounts:password_reset"), {"email": "uye@example.com"}
        )
        self.assertRedirects(response, reverse("accounts:password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        link = path_of(re.search(r"https?://\S+/parola/sifirla/\S+", mail.outbox[0].body).group(0))
        response = self.client.get(link, follow=True)  # Django swaps the token for a session
        form_url = response.redirect_chain[-1][0]
        new = "yeni-Uzun-Parola-77"
        response = self.client.post(form_url, {"new_password1": new, "new_password2": new})
        self.assertRedirects(response, reverse("accounts:login"))
        self.assertTrue(User.objects.get().check_password(new))

    def test_no_mail_for_unknown_or_unverified(self):
        User.objects.create_user("pasif", email="pasif@example.com", is_active=False)
        for email in ("pasif@example.com", "yok@example.com"):
            self.client.post(reverse("accounts:password_reset"), {"email": email})
        self.assertEqual(mail.outbox, [])


class MemberResultTests(AccountsTestCase):
    def setUp(self):
        super().setUp()
        self.user = make_member()
        self.quiz = self.make_quiz()

    def test_member_attempt_is_kept_and_reachable_from_another_session(self):
        self.client.force_login(self.user)
        attempt = self.solve(self.quiz)
        self.assertEqual(attempt.user, self.user)
        self.assertIsNone(attempt.expires_at)
        other = self.client_class()
        other.force_login(self.user)
        url = reverse("quizzes:result", args=[attempt.public_id])
        self.assertEqual(other.get(url).status_code, 200)
        stranger = self.client_class()
        stranger.force_login(make_member("baska", "baska@example.com"))
        self.assertEqual(stranger.get(url).status_code, 404)
        self.assertEqual(self.client_class().get(url).status_code, 404)

    def test_result_page_offers_membership_to_guests_only(self):
        attempt = self.solve(self.quiz)
        url = reverse("quizzes:result", args=[attempt.public_id])
        offer = "Sonucunu sakla"  # the navbar's guest menu links to sign-up for everyone
        self.assertContains(self.client.get(url), offer)
        self.client.force_login(self.user)
        self.assertNotContains(self.client.get(url), offer)

    def test_history_lists_and_deletes_own_results_only(self):
        self.client.force_login(self.user)
        mine = self.solve(self.quiz)
        other_user = make_member("baska", "baska@example.com")
        theirs = QuizAttempt.objects.create(
            quiz=self.quiz, quiz_version=1, answers_hash="x" * 64, user=other_user
        )
        response = self.client.get(reverse("accounts:history"))
        self.assertContains(response, str(mine.public_id))
        self.assertNotContains(response, str(theirs.public_id))
        bad = self.client.post(reverse("accounts:delete_result", args=[theirs.public_id]))
        self.assertEqual(bad.status_code, 404)
        self.client.post(reverse("accounts:delete_result", args=[mine.public_id]))
        self.assertQuerySetEqual(QuizAttempt.objects.all(), [theirs])

    def test_member_pages_need_login(self):
        for name in ("history", "favorites", "settings", "email_change", "delete"):
            response = self.client.get(reverse(f"accounts:{name}"))
            self.assertRedirects(
                response, f"{reverse('accounts:login')}?next={reverse(f'accounts:{name}')}"
            )

    def test_old_account_home_redirects_to_results(self):
        # The "Hesabım" overview was removed; old links and bookmarks still work.
        response = self.client.get("/hesap/")
        self.assertRedirects(response, reverse("accounts:history"), fetch_redirect_response=False)

    def test_history_queries_do_not_grow_with_results(self):
        self.client.force_login(self.user)
        self.solve(self.quiz)
        # session, user, result count, one page of results (quiz joined)
        with self.assertNumQueries(4):
            self.client.get(reverse("accounts:history"))
        for _ in range(3):
            self.solve(self.quiz)
        with self.assertNumQueries(4):
            self.client.get(reverse("accounts:history"))


class FavoriteTests(AccountsTestCase):
    def setUp(self):
        super().setUp()
        self.user = make_member()
        self.quiz = self.make_quiz(title="Hangi çiçeksin?")
        self.client.force_login(self.user)
        self.url = reverse("accounts:favorite", args=[self.quiz.slug])

    def test_add_and_remove(self):
        self.assertContains(self.client.get(self.url), "Favorilere ekle")
        self.client.post(self.url, {"action": "add"})
        self.client.post(self.url, {"action": "add"})  # idempotent
        self.assertEqual(Favorite.objects.count(), 1)
        listing = self.client.get(reverse("accounts:favorites"))
        self.assertContains(listing, "Hangi çiçeksin?")
        self.client.post(self.url, {"action": "remove"})
        self.assertFalse(Favorite.objects.exists())

    def test_unpublished_quizzes_are_hidden(self):
        services.set_favorite(self.user, self.quiz, True)
        Quiz.objects.filter(pk=self.quiz.pk).update(status=Quiz.Status.ARCHIVED)
        self.assertNotContains(self.client.get(reverse("accounts:favorites")), "Hangi çiçeksin?")
        self.assertEqual(self.client.get(self.url).status_code, 404)

    def test_quiz_page_links_here_without_personal_state(self):
        self.client.logout()
        response = self.client.get(reverse("catalog:quiz_detail", args=[self.quiz.slug]))
        self.assertContains(response, self.url)
        self.assertIn("public", response["Cache-Control"])


class EmailChangeTests(AccountsTestCase):
    def setUp(self):
        super().setUp()
        self.user = make_member()
        self.client.force_login(self.user)

    def request_change(self, email="yeni@example.com", password=PASSWORD):
        return self.client.post(
            reverse("accounts:email_change"), {"email": email, "password": password}
        )

    def test_change_flow(self):
        self.assertRedirects(self.request_change("Yeni@Example.com"), reverse("accounts:settings"))
        self.assertEqual(mail.outbox[0].to, ["yeni@example.com"])
        link = path_of(re.search(r"https?://\S+", mail.outbox[0].body).group(0))
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "uye@example.com")  # not before confirming
        self.client.post(link)
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "yeni@example.com")
        self.client.post(link)  # second use: the old address no longer matches
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "yeni@example.com")

    def test_wrong_password_and_taken_address(self):
        response = self.request_change(password="yanlis")
        self.assertContains(response, "Parola hatalı")
        make_member("baska", "alinmis@example.com")
        self.request_change("alinmis@example.com")
        self.assertEqual(mail.outbox, [])  # no mail, same response

    def test_token_of_another_member_is_rejected(self):
        self.request_change()
        link = path_of(re.search(r"https?://\S+", mail.outbox[0].body).group(0))
        self.client.force_login(make_member("baska", "baska@example.com"))
        self.client.post(link)
        self.assertFalse(User.objects.filter(email="yeni@example.com").exists())

    def test_link_carries_no_address(self):
        self.request_change()
        token = link_from(mail.outbox[0]).rstrip("/").rsplit("/", 1)[1]
        payload = signing.loads(token, salt="apps.accounts.email-change")
        self.assertEqual(set(payload), {"u", "d"})
        decoded = base64.urlsafe_b64decode(token.split(":")[0] + "==").decode(errors="ignore")
        self.assertNotIn("@", decoded)
        self.assertNotIn("@", token)

    def test_newer_request_voids_the_older_link(self):
        self.request_change("ilk@example.com")
        first = link_from(mail.outbox[0])
        self.request_change("ikinci@example.com")
        self.client.post(first)
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "uye@example.com")
        self.client.post(link_from(mail.outbox[1]))
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "ikinci@example.com")
        self.assertEqual(self.user.profile.pending_email, "")

    def test_old_format_link_with_addresses_is_rejected(self):
        token = signing.dumps(
            {"u": self.user.pk, "old": "uye@example.com", "new": "yeni@example.com"},
            salt="apps.accounts.email-change",
        )
        self.client.post(reverse("accounts:email_confirm", args=[token]))
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "uye@example.com")

    def test_user_without_profile_gets_404(self):
        admin = User.objects.create_superuser("yonetici", "y@example.com", PASSWORD)
        self.client.force_login(admin)
        self.assertEqual(self.client.get(reverse("accounts:email_change")).status_code, 404)

    def test_settings_page_groups_account_settings(self):
        response = self.client.get(reverse("accounts:settings"))
        self.assertContains(response, "Hesap ayarları")
        self.assertContains(response, 'name="display_name"')
        for name in ("accounts:email_change", "accounts:password_change", "accounts:delete"):
            self.assertContains(response, f'href="{reverse(name)}"')
        response = self.client.post(reverse("accounts:settings"), {"display_name": "Yeni Ad"})
        self.assertRedirects(response, reverse("accounts:settings"))

    def test_settings_without_profile_hides_profile_parts(self):
        admin = User.objects.create_superuser("yonetici", "y@example.com", PASSWORD)
        self.client.force_login(admin)
        response = self.client.get(reverse("accounts:settings"))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'name="display_name"')
        self.assertNotContains(response, reverse("accounts:email_change"))
        post = self.client.post(reverse("accounts:settings"), {"display_name": "X"})
        self.assertEqual(post.status_code, 404)


class DeleteAccountTests(AccountsTestCase):
    def setUp(self):
        super().setUp()
        self.user = make_member()
        self.quiz = self.make_quiz()
        self.client.force_login(self.user)

    def test_wrong_password_keeps_everything(self):
        response = self.client.post(
            reverse("accounts:delete"), {"password": "yanlis", "confirm": "on"}
        )
        self.assertContains(response, "Parola hatalı")
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())

    def test_deletes_member_and_all_their_data(self):
        attempt = self.solve(self.quiz)
        AIResult.objects.create(attempt=attempt)
        services.set_favorite(self.user, self.quiz, True)
        response = self.client.post(
            reverse("accounts:delete"), {"password": PASSWORD, "confirm": "on"}
        )
        self.assertRedirects(response, reverse("accounts:deleted"))
        self.assertFalse(User.objects.exists())
        self.assertFalse(Profile.objects.exists())
        self.assertFalse(QuizAttempt.objects.exists())
        self.assertFalse(AIResult.objects.exists())
        self.assertFalse(Favorite.objects.exists())
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_staff_cannot_delete_themselves_here(self):
        self.user.is_staff = True
        self.user.save()
        response = self.client.post(
            reverse("accounts:delete"), {"password": PASSWORD, "confirm": "on"}
        )
        self.assertContains(response, "Yönetici hesapları buradan silinemez")
        self.assertTrue(User.objects.filter(pk=self.user.pk).exists())


@override_settings(AI_USER_DAILY_LIMIT=2, AI_CLIENT_DAILY_LIMIT=1, AI_SESSION_DAILY_LIMIT=1)
class MemberAIQuotaTests(TestCase):
    def test_members_have_their_own_daily_limit(self):
        quota.reserve("client", "session", user_id=7)
        self.assertIsNone(quota.exceeded("client", "session", user_id=7))
        quota.reserve("client", "session", user_id=7)
        self.assertEqual(quota.exceeded("client", "session", user_id=7), "user_day")
        # The member's use does not touch guest limits for the same client and session.
        self.assertIsNone(quota.exceeded("client", "session"))

    def test_release_gives_the_member_slot_back(self):
        quota.reserve("c", "s", user_id=7)
        quota.reserve("c", "s", user_id=7)
        quota.release("c", "s", user_id=7)
        self.assertIsNone(quota.exceeded("c", "s", user_id=7))


class NavigationTests(AccountsTestCase):
    def test_navbar_has_the_same_account_link_for_everyone(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertContains(response, f'href="{reverse("accounts:history")}"')
        self.assertNotContains(response, "Hesabım<")

    def test_logout_asks_in_a_pop_up_without_a_token_on_cached_pages(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertContains(response, "data-logout-dialog")
        self.assertContains(response, f'href="{reverse("accounts:logout")}"')
        self.assertNotContains(response, "csrfmiddlewaretoken")

    @override_settings(ACCOUNTS_ENABLED=False)
    def test_no_account_links_while_closed(self):
        response = self.client.get(reverse("catalog:home"))
        self.assertNotContains(response, reverse("accounts:history"))
        self.assertNotContains(response, "data-logout-dialog")

    def test_robots_disallows_member_area(self):
        with override_settings(SEO_NOINDEX=False):
            self.assertContains(self.client.get("/robots.txt"), "Disallow: /hesap/")

    def test_unverified_cleanup_keeps_recent_signups(self):
        self.client.post(reverse("accounts:signup"), signup_data())
        self.assertEqual(services.delete_unverified(), 0)
        later = timezone.now() + timedelta(days=8)
        self.assertEqual(services.delete_unverified(later), 1)
