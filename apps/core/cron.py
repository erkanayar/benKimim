"""Daily cleanup, called by Vercel Cron (docs/DATABASE.md §3)."""

from datetime import timedelta

from axes.models import AccessAttempt
from django.conf import settings
from django.contrib.sessions.models import Session
from django.utils import timezone

from apps.accounts.services import delete_unverified
from apps.ai.models import AICacheEntry, AIQuotaCounter, AIUsage
from apps.quizzes.models import QuizAttempt


def cleanup() -> dict[str, int]:
    now = timezone.now()
    # Per-model count: the total would also include cascaded AI comments.
    _, deleted = QuizAttempt.objects.filter(expires_at__lt=now).delete()
    attempts = deleted.get(QuizAttempt._meta.label, 0)
    sessions, _ = Session.objects.filter(expire_date__lt=now).delete()
    lockouts, _ = AccessAttempt.objects.filter(
        attempt_time__lt=now - timedelta(hours=settings.AXES_COOLOFF_TIME)
    ).delete()
    ai_cache, _ = AICacheEntry.objects.filter(
        last_used_at__lt=now - timedelta(days=settings.AI_CACHE_RETENTION_DAYS)
    ).delete()
    ai_usage, _ = AIUsage.objects.filter(
        created_at__lt=now - timedelta(days=settings.AI_USAGE_RETENTION_DAYS)
    ).delete()
    # Day counters are useless after the day; month counters are kept for ~2 months.
    ai_quota, _ = AIQuotaCounter.objects.filter(updated_at__lt=now - timedelta(days=62)).delete()
    unverified = delete_unverified(now)
    return {
        "attempts": attempts,  # guests only (members' have no expiry); AI comments go too
        "sessions": sessions,
        "axes_attempts": lockouts,
        "ai_cache": ai_cache,
        "ai_usage": ai_usage,
        "ai_quota": ai_quota,
        "unverified_users": unverified,
    }
