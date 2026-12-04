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
        self.assertIn("https://ref.supabase.co", prod.SECURE_CSP_REPORT_ONLY["img-src"])

    def test_prod_settings_fail_without_secret_key(self):
        env = {k: v for k, v in PROD_ENV.items() if k != "DJANGO_SECRET_KEY"}
        with mock.patch.dict(os.environ, env, clear=True), mock.patch("environ.Env.read_env"):
            from django.core.exceptions import ImproperlyConfigured

            with self.assertRaises(ImproperlyConfigured):
                load_prod_settings()
