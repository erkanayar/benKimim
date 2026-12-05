import importlib
import os
import sys
from unittest import mock

from django.test import SimpleTestCase

PROD_ENV = {
    "DJANGO_SECRET_KEY": "x" * 50,
    "DJANGO_ALLOWED_HOSTS": "benkimim.example",
    "DJANGO_CSRF_TRUSTED_ORIGINS": "https://benkimim.example",
    "DATABASE_URL": "postgres://user:pass@pooler.example:6543/postgres",
    "SUPABASE_S3_ENDPOINT": "https://ref.storage.supabase.co/storage/v1/s3",
    "SUPABASE_S3_REGION": "eu-central-1",
    "SUPABASE_S3_ACCESS_KEY_ID": "key",
    "SUPABASE_S3_SECRET_ACCESS_KEY": "secret",
    "SUPABASE_PUBLIC_MEDIA_URL": "https://ref.supabase.co/storage/v1/object/public/public-media",
}


def load_prod_settings():
    for name in ("config.settings.prod", "config.settings.base"):
        sys.modules.pop(name, None)
    try:
        return importlib.import_module("config.settings.prod")
    finally:
        # Leave no half-configured modules behind for other tests.
        for name in ("config.settings.prod", "config.settings.base"):
            sys.modules.pop(name, None)


class ProdSettingsTests(SimpleTestCase):
    def test_prod_settings_load_from_environment(self):
        with mock.patch.dict(os.environ, PROD_ENV, clear=True), mock.patch("environ.Env.read_env"):
            prod = load_prod_settings()
        self.assertFalse(prod.DEBUG)
        self.assertTrue(prod.SECURE_SSL_REDIRECT)
        self.assertTrue(prod.SESSION_COOKIE_SECURE)
        db = prod.DATABASES["default"]
        self.assertEqual(db["ENGINE"], "django.db.backends.postgresql")
        self.assertEqual(db["PORT"], 6543)
        self.assertEqual(db["CONN_MAX_AGE"], 0)
        self.assertIsNone(db["OPTIONS"]["prepare_threshold"])
        media = prod.STORAGES["default"]["OPTIONS"]
        self.assertEqual(
            media["custom_domain"], "ref.supabase.co/storage/v1/object/public/public-media"
        )
        self.assertIn("https://ref.supabase.co", prod.SECURE_CSP["img-src"])
        self.assertFalse(hasattr(prod, "SECURE_CSP_REPORT_ONLY"))

    def test_allowed_hosts_strip_whitespace(self):
        env = {
            **PROD_ENV,
            "DJANGO_ALLOWED_HOSTS": " .vercel.app , benkimim.example ",
            "DJANGO_CSRF_TRUSTED_ORIGINS": " https://*.vercel.app ",
        }
        with mock.patch.dict(os.environ, env, clear=True), mock.patch("environ.Env.read_env"):
            prod = load_prod_settings()
        self.assertEqual(prod.ALLOWED_HOSTS, [".vercel.app", "benkimim.example"])
        self.assertEqual(prod.CSRF_TRUSTED_ORIGINS, ["https://*.vercel.app"])

    def test_vercel_system_hosts_are_allowed(self):
        env = {
            k: v
            for k, v in PROD_ENV.items()
            if not k.startswith("DJANGO_") or k == "DJANGO_SECRET_KEY"
        }
        env.update(
            {
                "VERCEL_URL": "benkimim-abc123-erkan12.vercel.app",
                "VERCEL_BRANCH_URL": "benkimim-git-main-erkan12.vercel.app",
                "VERCEL_PROJECT_PRODUCTION_URL": "benkimim-three.vercel.app",
            }
        )
        with mock.patch.dict(os.environ, env, clear=True), mock.patch("environ.Env.read_env"):
            prod = load_prod_settings()
        self.assertEqual(
            prod.ALLOWED_HOSTS,
            [
                "benkimim-abc123-erkan12.vercel.app",
                "benkimim-git-main-erkan12.vercel.app",
                "benkimim-three.vercel.app",
            ],
        )
        self.assertIn("https://benkimim-three.vercel.app", prod.CSRF_TRUSTED_ORIGINS)

    def test_hsts_defaults_for_vercel_app(self):
        with mock.patch.dict(os.environ, PROD_ENV, clear=True), mock.patch("environ.Env.read_env"):
            prod = load_prod_settings()
        self.assertEqual(prod.SECURE_HSTS_SECONDS, 3600)
        self.assertFalse(prod.SECURE_HSTS_INCLUDE_SUBDOMAINS)
        self.assertFalse(prod.SECURE_HSTS_PRELOAD)
        self.assertEqual(prod.SILENCED_SYSTEM_CHECKS, ["security.W005", "security.W021"])

    def test_hsts_on_own_domain_removes_silencing(self):
        env = {
            **PROD_ENV,
            "SECURE_HSTS_SECONDS": "31536000",
            "SECURE_HSTS_INCLUDE_SUBDOMAINS": "true",
        }
        with mock.patch.dict(os.environ, env, clear=True), mock.patch("environ.Env.read_env"):
            prod = load_prod_settings()
        self.assertEqual(prod.SECURE_HSTS_SECONDS, 31536000)
        self.assertTrue(prod.SECURE_HSTS_INCLUDE_SUBDOMAINS)
        self.assertEqual(prod.SILENCED_SYSTEM_CHECKS, ["security.W021"])

        with mock.patch.dict(os.environ, {**env, "SECURE_HSTS_PRELOAD": "true"}, clear=True):
            with mock.patch("environ.Env.read_env"):
                prod = load_prod_settings()
        self.assertEqual(prod.SILENCED_SYSTEM_CHECKS, [])

    def test_prod_settings_fail_without_any_host(self):
        env = {k: v for k, v in PROD_ENV.items() if k != "DJANGO_ALLOWED_HOSTS"}
        with mock.patch.dict(os.environ, env, clear=True), mock.patch("environ.Env.read_env"):
            from django.core.exceptions import ImproperlyConfigured

            with self.assertRaises(ImproperlyConfigured):
                load_prod_settings()

    def test_prod_settings_fail_without_secret_key(self):
        env = {k: v for k, v in PROD_ENV.items() if k != "DJANGO_SECRET_KEY"}
        with mock.patch.dict(os.environ, env, clear=True), mock.patch("environ.Env.read_env"):
            from django.core.exceptions import ImproperlyConfigured

            with self.assertRaises(ImproperlyConfigured):
                load_prod_settings()


class LoggingTests(SimpleTestCase):
    def test_http_client_request_lines_are_not_logged(self):
        import logging

        for name in ("httpx2", "httpcore2.connection", "openai"):
            self.assertFalse(logging.getLogger(name).isEnabledFor(logging.INFO), name)
            self.assertTrue(logging.getLogger(name).isEnabledFor(logging.WARNING), name)

    def test_csp_is_enforced_without_inline_code(self):
        from django.conf import settings
        from django.utils.csp import CSP

        self.assertEqual(settings.SECURE_CSP["script-src"], [CSP.SELF, CSP.NONCE])
        self.assertEqual(settings.SECURE_CSP["style-src"], [CSP.SELF])
        self.assertEqual(settings.SECURE_CSP["object-src"], [CSP.NONE])


class SecurityHeaderTests(SimpleTestCase):
    def test_permissions_policy_turns_off_unused_features_only(self):
        res = self.client.get("/robots.txt")
        policy = res["Permissions-Policy"]
        for feature in ("camera=()", "microphone=()", "geolocation=()", "payment=()"):
            self.assertIn(feature, policy)
        self.assertNotIn("web-share", policy)
        self.assertNotIn("clipboard-write", policy)
        self.assertIn("default-src 'self'", res["Content-Security-Policy"])
        self.assertNotIn("Content-Security-Policy-Report-Only", res.headers)
