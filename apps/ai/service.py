"""generate_for_attempt: the whole personalization flow (docs/AI_INTEGRATION.md §2.1).

The engine has already chosen the outcome; AI only words it for this person. Every
failure leaves the normal result in place.
"""

import hashlib
import logging
import time
from dataclasses import dataclass
from datetime import timedelta

import openai
import pydantic
from django.conf import settings
from django.core.cache import cache
from django.db import transaction
from django.db.models import F
from django.utils import timezone

from apps.catalog.models import Quiz

from . import prompts, quota
from .client import AUTH_PAUSE_CACHE_KEY, AUTH_PAUSE_SECONDS, AUTH_STATUS, ai_available, get_client
from .models import AICacheEntry, AIResult, AIUsage
from .schemas import AIPersonalization, ContentError, clean_content

logger = logging.getLogger(__name__)

PENDING_STALE_AFTER = timedelta(seconds=90)  # a crashed request may be retried after this


def eligible(attempt) -> bool:
    return ai_available() and attempt.quiz.ai_mode == Quiz.AIMode.ENRICH


def done_content(attempt) -> dict | None:
    """Already prepared comment for the result page (one query), if any."""
    result = AIResult.objects.filter(attempt=attempt, status=AIResult.Status.DONE).first()
    return result.content if result else None


def cache_key(attempt, template: prompts.Template, model: str) -> str:
    raw = ":".join(
        str(part)
        for part in (
            attempt.quiz_id,
            attempt.quiz_version,
            template.template_id or "default",
            template.version,
            model,
            attempt.answers_hash,
        )
    )
    return hashlib.sha256(raw.encode()).hexdigest()


@dataclass
class Call:
    """Outcome of one model call; content is None when it failed."""

    content: dict | None
    status: str
    input_tokens: int = 0
    output_tokens: int = 0
    latency_ms: int = 0


def call_model(
    template: prompts.Template, data: dict, model: str, effort: str | None = None
) -> Call:
    """One Responses API call with Structured Outputs; one retry on network/5xx errors."""
    request = {
        "model": model,
        "instructions": template.system_prompt,
        "input": prompts.build_input(template, data),
        "text_format": AIPersonalization,
        "max_output_tokens": template.max_output_tokens,
        "store": False,
    }
    effort = settings.AI_REASONING_EFFORT if effort is None else effort
    if effort:
        request["reasoning"] = {"effort": effort}

    started = time.monotonic()
    response, status = None, "error"
    for _try in range(2):
        try:
            response = get_client().responses.parse(**request)
            status = "ok"
            break
        except openai.APITimeoutError:  # no retry: it would double the wait
            status = "timeout"
            break
        except openai.RateLimitError:  # no retry on 429 (§7)
            status = "rate_limited"
            break
        except openai.APIConnectionError, openai.InternalServerError:
            status = "network"  # retried once
        except openai.AuthenticationError:  # expired or revoked key
            status = AUTH_STATUS
            break
        except openai.APIStatusError as exc:
            status = f"http_{exc.status_code}"
            break
        except openai.OpenAIError, pydantic.ValidationError:
            status = "error"
            break
    latency = int((time.monotonic() - started) * 1000)
    if response is None:
        return Call(None, status, latency_ms=latency)

    usage = getattr(response, "usage", None)
    tokens = {
        "input_tokens": getattr(usage, "input_tokens", 0) or 0,
        "output_tokens": getattr(usage, "output_tokens", 0) or 0,
        "latency_ms": latency,
    }
    if _refused(response):
        return Call(None, "refusal", **tokens)
    if getattr(response, "status", "completed") != "completed":
        return Call(None, "incomplete", **tokens)
    parsed = getattr(response, "output_parsed", None)
    if parsed is None:
        return Call(None, "validation", **tokens)
    try:
        return Call(clean_content(parsed), "ok", **tokens)
    except ContentError as exc:
        return Call(None, f"validation_{exc}", **tokens)


def _refused(response) -> bool:
    for item in getattr(response, "output", None) or []:
        for part in getattr(item, "content", None) or []:
            if getattr(part, "type", "") == "refusal":
                return True
    return False


def _claim(attempt) -> tuple[AIResult, bool]:
    """Lock the attempt's AIResult; True when this request should do the work."""
    with transaction.atomic():
        result, created = AIResult.objects.select_for_update().get_or_create(attempt=attempt)
        if created:
            return result, True
        if result.status == AIResult.Status.DONE:
            return result, False
        fresh = result.updated_at > timezone.now() - PENDING_STALE_AFTER
        if result.status == AIResult.Status.PENDING and fresh:
            return result, False
        result.status = AIResult.Status.PENDING
        result.error_code = ""
        result.save(update_fields=["status", "error_code", "updated_at"])
        return result, True


def _finish(result: AIResult, status: str, **fields) -> AIResult:
    for name, value in fields.items():
        setattr(result, name, value)
    result.status = status
    result.save()
    return result


def generate_for_attempt(
    attempt, client_key: str, session_key: str | None, user_id: int | None = None
) -> AIResult:
    result, mine = _claim(attempt)
    if not mine:
        return result

    model = settings.OPENAI_MODEL
    template = prompts.active_template(attempt.quiz)
    key = cache_key(attempt, template, model)
    meta = {"model": model, "prompt_version": template.version}

    entry = AICacheEntry.objects.filter(cache_key=key).first()
    if entry is not None:
        AICacheEntry.objects.filter(pk=entry.pk).update(
            hit_count=F("hit_count") + 1, last_used_at=timezone.now()
        )
        return _finish(result, AIResult.Status.DONE, content=entry.content, source="cache", **meta)

    if cache.get(AUTH_PAUSE_CACHE_KEY):  # key was just rejected: do not call OpenAI again
        return _finish(result, AIResult.Status.FAILED, error_code="auth_paused", **meta)

    limit = quota.exceeded(client_key, session_key, user_id)
    if limit:
        return _finish(result, AIResult.Status.SKIPPED_QUOTA, error_code=limit, **meta)
    quota.reserve(client_key, session_key, user_id)

    data = prompts.prompt_data(attempt.quiz.title, attempt.outcome_snapshot, attempt.answers)
    call = call_model(template, data, model)
    cost = quota.estimate_cost(call.input_tokens, call.output_tokens)
    AIUsage.objects.create(
        ai_result=result,
        quiz=attempt.quiz,
        model=model,
        input_tokens=call.input_tokens,
        output_tokens=call.output_tokens,
        cost_usd=cost,
        latency_ms=call.latency_ms,
        status=call.status,
    )
    quota.add_cost(cost)

    if call.status == AUTH_STATUS:
        cache.set(AUTH_PAUSE_CACHE_KEY, True, AUTH_PAUSE_SECONDS)
        logger.error("OpenAI rejected the API key (401); AI calls paused for 10 minutes")
    if call.content is None:
        logger.warning("AI generation failed: %s", call.status)  # code only, no content
        quota.release(client_key, session_key, user_id)
        return _finish(result, AIResult.Status.FAILED, error_code=call.status[:32], **meta)

    AICacheEntry.objects.get_or_create(
        cache_key=key, defaults={"quiz": attempt.quiz, "content": call.content}
    )
    return _finish(result, AIResult.Status.DONE, content=call.content, source="generated", **meta)
