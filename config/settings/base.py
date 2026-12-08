"""Shared settings for every environment.

Environment-specific values live in dev.py / test.py / prod.py.
Secrets are read only from environment variables (or a local, git-ignored .env).
"""

from pathlib import Path

import environ
from django.utils.csp import CSP

BASE_DIR = Path(__file__).resolve().parent.parent.parent

env = environ.Env()


def _env_number(name, default, cast=float):
    """Like env.float/env.int, but an empty value (as in .env.example) means the default."""
    value = env.str(name, default="").strip()
    return cast(value) if value else default


# Local development convenience only; on Vercel the real environment is used.
environ.Env.read_env(BASE_DIR / ".env", overwrite=False)

# SECRET_KEY is set per environment (required from env in prod.py).
DEBUG = False
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS", default=[])
CSRF_TRUSTED_ORIGINS = env.list("DJANGO_CSRF_TRUSTED_ORIGINS", default=[])

SITE_URL = env("SITE_URL", default="http://localhost:8000")
# Staging / pre-launch: every page gets "noindex" and robots.txt disallows everything.
SEO_NOINDEX = env.bool("SEO_NOINDEX", default=False)
# Google Search Console "HTML tag" verification code (the content value only); empty = no tag.
GOOGLE_SITE_VERIFICATION = env("GOOGLE_SITE_VERIFICATION", default="")

# Hard-to-guess admin path, e.g. "yonetim-xxxx/". Must end with a slash.
ADMIN_URL = env("ADMIN_URL", default="yonetim/")
# Admin 2FA (TOTP, K13, docs/SECURITY_PRIVACY.md §11). Off for now (user decision 2026-12-06);
# set ADMIN_OTP_REQUIRED=true (Vercel env + redeploy) to require a code at admin login.
ADMIN_OTP_REQUIRED = env.bool("ADMIN_OTP_REQUIRED", default=False)
# Issuer shown in the authenticator app.
OTP_TOTP_ISSUER = "benkimim?"

INSTALLED_APPS = [
    "apps.core.admin_apps.AdminConfig",  # django.contrib.admin with the 2FA site
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",
    "axes",
    "django_otp",
    "django_otp.plugins.otp_totp",
    "django_otp.plugins.otp_static",
    "apps.core",
    "apps.catalog",
    "apps.quizzes",
    "apps.pages",
    "apps.seo",
    "apps.ai",
    "apps.accounts",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django_otp.middleware.OTPMiddleware",
    "apps.accounts.middleware.MemberHintCookieMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django.middleware.csp.ContentSecurityPolicyMiddleware",
    "apps.core.middleware.PermissionsPolicyMiddleware",
    "apps.catalog.middleware.QuizSlugRedirectMiddleware",
    # Must stay last (django-axes requirement).
    "axes.middleware.AxesMiddleware",
]

AUTHENTICATION_BACKENDS = [
    # Must be first: blocks authentication while a lockout is active.
    "axes.backends.AxesStandaloneBackend",
    # Lets the login form tell an unverified (inactive) member to confirm their e-mail
    # instead of a generic "wrong password" (which would also count towards a lockout).
    "django.contrib.auth.backends.AllowAllUsersModelBackend",
]

# Membership (Phase 8, apps/accounts).
LOGIN_URL = "accounts:login"
LOGIN_REDIRECT_URL = "accounts:dashboard"
LOGOUT_REDIRECT_URL = "catalog:home"
PASSWORD_RESET_TIMEOUT = 60 * 30  # verification, reset and e-mail change links: 30 minutes
# Never-verified sign-ups are removed by the daily cron after this many days.
UNVERIFIED_ACCOUNT_DAYS = 7
SIGNUP_RATE_LIMIT = 5  # per client per hour (also e-mail resend / password reset)

# E-mail (K6: Gmail SMTP with an app password). Without EMAIL_HOST nothing is sent.
# Membership (optional for visitors) is open once EMAIL_HOST is set; ACCOUNTS_ENABLED=false closes
# it (pages answer 503 "Üyelik yakında" and no account links are shown).
EMAIL_HOST = env("EMAIL_HOST", default="")
EMAIL_PORT = _env_number("EMAIL_PORT", 587, int)
EMAIL_HOST_USER = env("EMAIL_HOST_USER", default="")
EMAIL_HOST_PASSWORD = env("EMAIL_HOST_PASSWORD", default="")
EMAIL_USE_TLS = True
EMAIL_TIMEOUT = 10
DEFAULT_FROM_EMAIL = env("DEFAULT_FROM_EMAIL", default="benkimim? <noreply@localhost>")
SERVER_EMAIL = DEFAULT_FROM_EMAIL
EMAIL_BACKEND = (
    "django.core.mail.backends.smtp.EmailBackend"
    if EMAIL_HOST
    else "django.core.mail.backends.dummy.EmailBackend"
)
ACCOUNTS_ENABLED = env.bool("ACCOUNTS_ENABLED", default=True) and bool(EMAIL_HOST)

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.template.context_processors.csp",
                "apps.seo.context_processors.site",
                "apps.core.context_processors.features",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Internationalization: Turkish UI, multilingual-ready.
LANGUAGE_CODE = "tr"
LANGUAGES = [("tr", "Türkçe")]
LOCALE_PATHS = [BASE_DIR / "locale"]
TIME_ZONE = "Europe/Istanbul"
USE_I18N = True
USE_TZ = True

# Static files: Tailwind output is compiled into static/css/app.css before collectstatic.
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Shared cache across serverless instances, no Redis (see ARCHITECTURE.md §6).
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.db.DatabaseCache",
        "LOCATION": "django_cache",
        "TIMEOUT": 300,
    }
}

SESSION_COOKIE_AGE = 60 * 60 * 24 * 14
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
X_FRAME_OPTIONS = "DENY"
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"

PERMISSIONS_POLICY_OFF = [
    "camera",
    "microphone",
    "geolocation",
    "payment",
    "usb",
    "serial",
    "bluetooth",
    "browsing-topics",
]

# Content Security Policy, enforced in every environment (docs/SECURITY_PRIVACY.md §1).
# No inline scripts or styles: scripts need the per-request nonce, styles come from app.css.
# prod.py adds the Supabase Storage host to img-src.
SECURE_CSP = {
    "default-src": [CSP.SELF],
    "script-src": [CSP.SELF, CSP.NONCE],
    "style-src": [CSP.SELF],
    "img-src": [CSP.SELF, "data:", "blob:"],
    "font-src": [CSP.SELF],
    "connect-src": [CSP.SELF],
    "object-src": [CSP.NONE],
    "frame-ancestors": [CSP.NONE],
    "form-action": [CSP.SELF],
    "base-uri": [CSP.SELF],
}

# Admin brute-force protection (django-axes). Attempts are stored in the database.
AXES_FAILURE_LIMIT = 5
AXES_COOLOFF_TIME = 1  # hours
AXES_LOCKOUT_PARAMETERS = [["ip_address", "username"]]
AXES_RESET_ON_SUCCESS = True
# Data minimization: do not keep a log of successful logins (IP + user agent).
AXES_DISABLE_ACCESS_LOG = True
AXES_CLIENT_IP_CALLABLE = "apps.core.net.client_ip"
AXES_LOCKOUT_TEMPLATE = "accounts/lockout.html"
# Proxy IP headers are trusted only where the platform sets them (prod.py).
TRUST_PROXY_IP_HEADERS = False

# Guest results (docs/DATABASE.md §3) and the complete endpoint's rate limit.
ATTEMPT_RETENTION_DAYS = 30
COMPLETE_RATE_LIMIT = 10  # submissions per client per minute
FEEDBACK_RATE_LIMIT = 20  # “uydu mu?” answers per client per minute
# HMAC salt for pseudonymous client keys (raw IPs are never stored). Falls back to
# SECRET_KEY when unset so local development works; set it on Vercel.
CLIENT_KEY_SALT = env("CLIENT_KEY_SALT", default="")
# Vercel Cron sends "Authorization: Bearer <CRON_SECRET>"; empty disables the endpoint.
CRON_SECRET = env("CRON_SECRET", default="")

# OpenAI personalization (docs/AI_INTEGRATION.md). Off unless enabled, keyed and modeled.
OPENAI_API_KEY = env("OPENAI_API_KEY", default="")
OPENAI_MODEL = env("OPENAI_MODEL", default="")
AI_ENABLED = env.bool("AI_ENABLED", default=False)
# Expiry date of the OpenAI key (YYYY-MM-DD); admin warns 7 days before. Empty = unknown.
OPENAI_KEY_EXPIRES_AT = env.str("OPENAI_KEY_EXPIRES_AT", default="").strip() or None
AI_TIMEOUT_SECONDS = _env_number("AI_TIMEOUT_SECONDS", 25)
AI_REASONING_EFFORT = env("AI_REASONING_EFFORT", default="")  # only for reasoning models
AI_MONTHLY_BUDGET_USD = _env_number("AI_MONTHLY_BUDGET_USD", 1)
AI_DAILY_REQUEST_LIMIT = _env_number("AI_DAILY_REQUEST_LIMIT", 60, int)
AI_CLIENT_DAILY_LIMIT = _env_number("AI_CLIENT_DAILY_LIMIT", 4, int)
AI_SESSION_DAILY_LIMIT = _env_number("AI_SESSION_DAILY_LIMIT", 4, int)
# Members get one daily limit of their own instead of the client/session limits above.
AI_USER_DAILY_LIMIT = _env_number("AI_USER_DAILY_LIMIT", 8, int)
AI_PRICE_INPUT_PER_MTOK = _env_number("AI_PRICE_INPUT_PER_MTOK", 0)
AI_PRICE_OUTPUT_PER_MTOK = _env_number("AI_PRICE_OUTPUT_PER_MTOK", 0)
AI_CACHE_RETENTION_DAYS = 90
AI_USAGE_RETENTION_DAYS = 400  # ~13 months of statistics

# `manage.py seed_demo` refuses to run unless this is on (dev/test, or set for staging).
DEMO_SEED_ALLOWED = env.bool("DEMO_SEED_ALLOWED", default=False)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {
        "django": {"handlers": ["console"], "level": "INFO", "propagate": False},
        # The OpenAI SDK's HTTP client logs every request line at INFO; keep only problems.
        "httpx2": {"handlers": ["console"], "level": "WARNING", "propagate": False},
        "httpcore2": {"handlers": ["console"], "level": "WARNING", "propagate": False},
        "openai": {"handlers": ["console"], "level": "WARNING", "propagate": False},
    },
}
