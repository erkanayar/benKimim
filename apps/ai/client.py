"""The only place the OpenAI client is built (key and model come from env)."""

from functools import cache

from django.conf import settings
from openai import OpenAI


def ai_available() -> bool:
    return bool(settings.AI_ENABLED and settings.OPENAI_API_KEY and settings.OPENAI_MODEL)


@cache
def get_client() -> OpenAI:
    # Retries are handled in service.call_model (never on 429 or timeout).
    return OpenAI(
        api_key=settings.OPENAI_API_KEY, timeout=settings.AI_TIMEOUT_SECONDS, max_retries=0
    )
