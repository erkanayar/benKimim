"""Settings for the automated test suite: in-memory DB/storage, no external services."""

from .base import *  # noqa: F403

DEBUG = False
SECRET_KEY = "test-only-secret-key"
ALLOWED_HOSTS = ["testserver", "localhost"]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }
}

STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.InMemoryStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}

# The DatabaseCache table is not created by the test runner; use local memory.
CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}

PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]

# Tests never call real external APIs.
OPENAI_API_KEY = ""

DEMO_SEED_ALLOWED = True
AXES_VERBOSE = False

CLIENT_KEY_SALT = "test-salt"
CRON_SECRET = "test-cron-secret"

# Admin tests use force_login; 2FA tests switch this on (apps/core/tests/test_admin_2fa.py).
ADMIN_OTP_REQUIRED = False
