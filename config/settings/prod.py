"""Production / staging settings (Vercel + Supabase).

Values marked [DOĞRULA] in docs/DEPLOYMENT.md are verified in the Phase 1 deployment spike.
"""

from django.core.exceptions import ImproperlyConfigured

from .base import *  # noqa: F403
from .base import SECURE_CSP, env


def _clean(values):
    """Strip whitespace from env list items and drop empties (django-environ keeps spaces)."""
    return [value.strip() for value in values if value and value.strip()]


DEBUG = False
SECRET_KEY = env("DJANGO_SECRET_KEY")

# Hostnames Vercel assigns to each deployment (system env vars, no scheme).
# Exposed when "Automatically expose System Environment Variables" is on.
VERCEL_HOSTS = _clean(
    env(name, default="")
    for name in ("VERCEL_URL", "VERCEL_BRANCH_URL", "VERCEL_PROJECT_PRODUCTION_URL")
)
ALLOWED_HOSTS = list(
    dict.fromkeys(_clean(env.list("DJANGO_ALLOWED_HOSTS", default=[])) + VERCEL_HOSTS)
)
CSRF_TRUSTED_ORIGINS = list(
    dict.fromkeys(
        _clean(env.list("DJANGO_CSRF_TRUSTED_ORIGINS", default=[]))
        + [f"https://{host}" for host in VERCEL_HOSTS]
    )
)
# Absolute URLs (canonical, OG, sitemap): SITE_URL, else the Vercel production domain.
_production_host = env("VERCEL_PROJECT_PRODUCTION_URL", default="").strip()
SITE_URL = env("SITE_URL", default="") or (
    f"https://{_production_host}" if _production_host else "http://localhost:8000"
)

if not ALLOWED_HOSTS:
    raise ImproperlyConfigured("Set DJANGO_ALLOWED_HOSTS (or run on Vercel with system env vars).")

# Supabase Supavisor transaction pooler (port 6543): no persistent connections,
# no server-side cursors, prepared statements disabled.
DATABASES = {"default": env.db("DATABASE_URL")}
DATABASES["default"].update(
    {
        "CONN_MAX_AGE": 0,
        "CONN_HEALTH_CHECKS": False,
        "DISABLE_SERVER_SIDE_CURSORS": True,
        "OPTIONS": {"sslmode": "require", "prepare_threshold": None},
    }
)

# Media on Supabase Storage via its S3-compatible API; public, permanent URLs.
SUPABASE_PUBLIC_MEDIA_URL = env("SUPABASE_PUBLIC_MEDIA_URL")
STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3.S3Storage",
        "OPTIONS": {
            "endpoint_url": env("SUPABASE_S3_ENDPOINT"),
            "region_name": env("SUPABASE_S3_REGION"),
            "access_key": env("SUPABASE_S3_ACCESS_KEY_ID"),
            "secret_key": env("SUPABASE_S3_SECRET_ACCESS_KEY"),
            "bucket_name": env("SUPABASE_STORAGE_BUCKET", default="public-media"),
            "addressing_style": "path",
            "signature_version": "s3v4",
            "querystring_auth": False,
            "file_overwrite": False,
            # e.g. "<ref>.supabase.co/storage/v1/object/public/public-media" (no scheme)
            "custom_domain": SUPABASE_PUBLIC_MEDIA_URL.removeprefix("https://").rstrip("/"),
        },
    },
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"},
}

# Security (docs/SECURITY_PRIVACY.md §1).
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
# Vercel sets X-Real-IP / X-Forwarded-For itself (used by django-axes and rate limits).
TRUST_PROXY_IP_HEADERS = True
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = env.int("SECURE_HSTS_SECONDS", default=3600)
# includeSubDomains / preload only make sense on our own domain (Phase 7, docs/DEPLOYMENT.md).
# Turn them on with env vars once the domain is live; their checks stay silenced while off.
SECURE_HSTS_INCLUDE_SUBDOMAINS = env.bool("SECURE_HSTS_INCLUDE_SUBDOMAINS", default=False)
SECURE_HSTS_PRELOAD = env.bool("SECURE_HSTS_PRELOAD", default=False)
SILENCED_SYSTEM_CHECKS = [
    check
    for check, enabled in (
        ("security.W005", SECURE_HSTS_INCLUDE_SUBDOMAINS),
        ("security.W021", SECURE_HSTS_PRELOAD),
    )
    if not enabled
]
SESSION_COOKIE_SECURE = True
# Admin 2FA cannot be switched off by an env var in production.
ADMIN_OTP_REQUIRED = True
CSRF_COOKIE_SECURE = True

_media_host = "https://" + SUPABASE_PUBLIC_MEDIA_URL.removeprefix("https://").split("/")[0]
# Enforced CSP from base.py, plus the public media host for images.
SECURE_CSP = {**SECURE_CSP, "img-src": [*SECURE_CSP["img-src"], _media_host]}
