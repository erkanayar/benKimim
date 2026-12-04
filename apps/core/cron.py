"""Daily cleanup, called by Vercel Cron (docs/DATABASE.md §3)."""

from datetime import timedelta

from axes.models import AccessAttempt
from django.conf import settings
from django.contrib.sessions.models import Session
from django.utils import timezone

from apps.quizzes.models import QuizAttempt


def cleanup() -> dict[str, int]:
    now = timezone.now()
    attempts, _ = QuizAttempt.objects.filter(expires_at__lt=now).delete()
    sessions, _ = Session.objects.filter(expire_date__lt=now).delete()
    lockouts, _ = AccessAttempt.objects.filter(
        attempt_time__lt=now - timedelta(hours=settings.AXES_COOLOFF_TIME)
    ).delete()
    return {"attempts": attempts, "sessions": sessions, "axes_attempts": lockouts}
