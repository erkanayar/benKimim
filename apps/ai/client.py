"""The only place the OpenAI client is built (key and model come from env)."""

from datetime import date, timedelta
from functools import cache

from django.conf import settings
from django.utils import timezone
from openai import OpenAI

KEY_WARNING_DAYS = 7
# After OpenAI rejects the key (401), skip calls for a while instead of failing every click.
AUTH_PAUSE_CACHE_KEY = "ai:auth-rejected"
AUTH_PAUSE_SECONDS = 600
AUTH_STATUS = "auth"


def ai_available() -> bool:
    return bool(settings.AI_ENABLED and settings.OPENAI_API_KEY and settings.OPENAI_MODEL)


@cache
def get_client() -> OpenAI:
    # Retries are handled in service.call_model (never on 429 or timeout).
    return OpenAI(
        api_key=settings.OPENAI_API_KEY, timeout=settings.AI_TIMEOUT_SECONDS, max_retries=0
    )


def key_days_left() -> int | None:
    """Days until the OpenAI key expires (negative once expired); None if not configured."""
    if not settings.OPENAI_KEY_EXPIRES_AT:
        return None
    try:
        expires = date.fromisoformat(settings.OPENAI_KEY_EXPIRES_AT)
    except ValueError:
        return None
    return (expires - timezone.localdate()).days


def key_rejected_recently() -> bool:
    """True when OpenAI answered 401 (expired or revoked key) in the last 24 hours."""
    from .models import AIUsage

    since = timezone.now() - timedelta(hours=24)
    return AIUsage.objects.filter(status=AUTH_STATUS, created_at__gte=since).exists()
