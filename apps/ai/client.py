"""The only place the OpenAI client is built (key and model come from env)."""

from datetime import date
from functools import cache

from django.conf import settings
from django.utils import timezone
from openai import OpenAI

KEY_WARNING_DAYS = 7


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
