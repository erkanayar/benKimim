from django.conf import settings
from django.test import SimpleTestCase

# .env.example is on GitHub: it may hold only setting names and these harmless defaults.
# Any other value (a password, key or URL pasted by mistake) fails the test before it is
# committed. Adding a new harmless default means adding it here on purpose.
ALLOWED_DEFAULTS = {
    "DJANGO_SETTINGS_MODULE": "config.settings.dev",
    "SEO_NOINDEX": "false",
    "ADMIN_OTP_REQUIRED": "false",
    "SECURE_HSTS_SECONDS": "3600",
    "SECURE_HSTS_INCLUDE_SUBDOMAINS": "false",
    "SECURE_HSTS_PRELOAD": "false",
    "SUPABASE_STORAGE_BUCKET": "public-media",
    "AI_ENABLED": "false",
    "AI_TIMEOUT_SECONDS": "25",
    "AI_MONTHLY_BUDGET_USD": "1",
    "AI_DAILY_REQUEST_LIMIT": "30",
    "AI_CLIENT_DAILY_LIMIT": "2",
    "AI_SESSION_DAILY_LIMIT": "2",
    "AI_USER_DAILY_LIMIT": "5",
    "EMAIL_PORT": "587",
    "DEMO_SEED_ALLOWED": "false",
}


def read_env_example():
    entries = {}
    path = settings.BASE_DIR / ".env.example"
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        name, sep, value = line.partition("=")
        entries[name.strip()] = (number, sep, value.strip())
    return entries


class EnvExampleTests(SimpleTestCase):
    def test_every_line_is_a_setting_name(self):
        for name, (number, sep, _value) in read_env_example().items():
            with self.subTest(line=number):
                self.assertEqual(sep, "=", f"line {number} is not NAME=value")
                self.assertRegex(name, r"^[A-Z][A-Z0-9_]*$")

    def test_only_harmless_defaults_have_values(self):
        for name, (number, _sep, value) in read_env_example().items():
            with self.subTest(name=name):
                expected = ALLOWED_DEFAULTS.get(name, "")
                # The message names the line only, never the value: it may be a secret.
                self.assertTrue(
                    value == expected,
                    f".env.example line {number} ({name}) must be "
                    + (f"'{expected}'" if expected else "empty")
                    + ". Put real values in .env or on Vercel, never here.",
                )
