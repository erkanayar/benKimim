import os
from io import StringIO
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django_otp.oath import TOTP
from django_otp.plugins.otp_static.models import StaticDevice
from django_otp.plugins.otp_totp.models import TOTPDevice

from .test_settings import PROD_ENV, load_prod_settings

PASSWORD = "uzun-ve-guclu-parola-123"


def current_code(device: TOTPDevice) -> str:
    totp = TOTP(device.bin_key, device.step, device.t0, device.digits, device.drift)
    return f"{totp.token():0{device.digits}d}"


@override_settings(ADMIN_OTP_REQUIRED=True)
class AdminTwoFactorTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_superuser("yonetici", "", PASSWORD)
        self.totp = TOTPDevice.objects.create(user=self.user, name="Telefon", confirmed=True)
        self.login_url = reverse("admin:login")
        self.index_url = reverse("admin:index")

    def login(self, code="", username="yonetici", password=PASSWORD):
        return self.client.post(
            self.login_url,
            {"username": username, "password": password, "otp_token": code, "next": self.index_url},
        )

    def assert_logged_out(self):
        response = self.client.get(self.index_url)
        self.assertRedirects(response, f"{self.login_url}?next={self.index_url}")

    def test_login_page_asks_for_code_without_inline_code(self):
        response = self.client.get(self.login_url)
        self.assertTemplateUsed(response, "admin/otp_login.html")
        self.assertContains(response, 'name="otp_token"')
        self.assertContains(response, 'autocomplete="one-time-code"')
        self.assertNotContains(response, 'name="otp_device"')
        self.assertNotContains(response, "otp_challenge")
        html = response.content.decode()
        self.assertNotIn("<script>", html)
        self.assertNotIn(" style=", html)
        self.assertIn("Content-Security-Policy", response.headers)

    def test_password_alone_is_not_enough(self):
        response = self.login(code="")
        self.assertContains(response, "6 haneli kodu gir")
        self.assertNotContains(response, PASSWORD)  # password is not echoed back
        self.assert_logged_out()

    def test_wrong_code_is_rejected(self):
        response = self.login(code="000000" if current_code(self.totp) != "000000" else "111111")
        self.assertContains(response, "Kod geçersiz")
        self.assert_logged_out()

    def test_wrong_password_with_valid_code_is_rejected(self):
        self.login(code=current_code(self.totp), password="yanlis")
        self.assert_logged_out()

    def test_correct_code_logs_in(self):
        response = self.login(code=current_code(self.totp))
        self.assertRedirects(response, self.index_url)
        self.assertEqual(self.client.get(self.index_url).status_code, 200)

    def test_backup_code_works_once_and_does_not_touch_totp(self):
        static = StaticDevice.objects.create(user=self.user, name="Yedek", confirmed=True)
        static.token_set.create(token="yedekkod")
        self.assertRedirects(self.login(code="yedekkod"), self.index_url)
        self.client.logout()
        self.assertContains(self.login(code="yedekkod"), "Kod geçersiz")
        self.totp.refresh_from_db()
        self.assertEqual(self.totp.throttling_failure_count, 0)

    def test_failed_code_does_not_throttle_backup_codes(self):
        static = StaticDevice.objects.create(user=self.user, name="Yedek", confirmed=True)
        self.login(code="000000" if current_code(self.totp) != "000000" else "111111")
        static.refresh_from_db()
        self.assertEqual(static.throttling_failure_count, 0)

    def test_repeated_failures_are_throttled(self):
        wrong = "000000" if current_code(self.totp) != "000000" else "111111"
        self.login(code=wrong)
        response = self.login(code=current_code(self.totp))
        self.assertContains(response, "Çok fazla hatalı deneme")
        self.assert_logged_out()

    def test_user_without_device_cannot_log_in(self):
        get_user_model().objects.create_superuser("cihazsiz", "", PASSWORD)
        response = self.login(code="123456", username="cihazsiz")
        self.assertContains(response, "uygun bir doğrulama cihazı yok")
        self.assert_logged_out()

    def test_session_without_otp_verification_is_refused(self):
        self.client.force_login(self.user)
        self.assert_logged_out()

    def test_bootstrap_command_adds_backup_code(self):
        out = StringIO()
        call_command("addstatictoken", "yonetici", stdout=out)
        token = out.getvalue().strip()
        self.assertTrue(StaticDevice.objects.filter(user=self.user, token_set__token=token))
        self.assertRedirects(self.login(code=token), self.index_url)

    def test_qr_code_page_for_device_setup(self):
        self.login(code=current_code(self.totp))
        url = reverse("admin:otp_totp_totpdevice_qrcode", args=[self.totp.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "image/svg+xml")


class AdminTwoFactorSwitchTests(TestCase):
    def test_password_only_login_while_two_factor_is_off(self):
        response = self.client.get(reverse("admin:login"))
        self.assertTemplateUsed(response, "admin/login.html")
        self.assertNotContains(response, 'name="otp_token"')
        get_user_model().objects.create_superuser("yonetici", "", PASSWORD)
        response = self.client.post(
            reverse("admin:login"),
            {"username": "yonetici", "password": PASSWORD, "next": reverse("admin:index")},
        )
        self.assertRedirects(response, reverse("admin:index"))

    def test_prod_two_factor_is_off_by_default_and_env_switchable(self):
        with mock.patch.dict(os.environ, PROD_ENV, clear=True), mock.patch("environ.Env.read_env"):
            prod = load_prod_settings()
        self.assertFalse(prod.ADMIN_OTP_REQUIRED)
        self.assertIn("django_otp.middleware.OTPMiddleware", prod.MIDDLEWARE)

        env = {**PROD_ENV, "ADMIN_OTP_REQUIRED": "true"}
        with mock.patch.dict(os.environ, env, clear=True), mock.patch("environ.Env.read_env"):
            prod = load_prod_settings()
        self.assertTrue(prod.ADMIN_OTP_REQUIRED)
