"""Figures for the admin home page (2026-12-08 admin redesign).

A fixed, small number of aggregate queries; no per-row lookups. Only counts, titles and
costs: no answers, client keys or other personal data.
"""

from datetime import timedelta
from decimal import Decimal

from django.conf import settings
from django.db.models import Count, F, FloatField, Q, Sum
from django.db.models.functions import Cast
from django.utils import timezone

from apps.ai.client import ai_available, key_days_left
from apps.ai.models import AIUsage
from apps.catalog.models import Quiz
from apps.quizzes.models import Outcome, QuizAttempt

RECENT_RESULTS = 8
TOP_QUIZZES = 6
WEAK_OUTCOMES = 5
# An outcome needs this many answers before its "uydu mu?" rate says anything.
MIN_FIT_ANSWERS = 3


def _percent(part, whole):
    return round(100 * part / whole) if whole else None


def _fit(yes, no):
    yes, no = yes or 0, no or 0
    return {"percent": _percent(yes, yes + no), "total": yes + no}


def quiz_counts():
    rows = dict(Quiz.objects.values_list("status").annotate(n=Count("id")))
    return {
        "published": rows.get(Quiz.Status.PUBLISHED, 0),
        "draft": rows.get(Quiz.Status.DRAFT, 0),
        "archived": rows.get(Quiz.Status.ARCHIVED, 0),
    }


def result_counts(now):
    day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    return QuizAttempt.objects.aggregate(
        today=Count("id", filter=Q(created_at__gte=day_start)),
        week=Count("id", filter=Q(created_at__gte=now - timedelta(days=7))),
    )


def ai_summary(now):
    day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    month_start = day_start.replace(day=1)
    usage = AIUsage.objects.filter(created_at__gte=month_start).aggregate(
        calls=Count("id"),
        cost=Sum("cost_usd", default=Decimal(0)),
        today=Count("id", filter=Q(created_at__gte=day_start)),
        failed=Count("id", filter=~Q(status="ok")),
    )
    budget = Decimal(str(settings.AI_MONTHLY_BUDGET_USD or 0))
    return {
        **usage,
        "enabled": ai_available(),
        "budget": budget,
        "budget_percent": min(_percent(usage["cost"], budget) or 0, 100) if budget else None,
        "key_days_left": key_days_left(),
    }


def fit_overall():
    totals = Outcome.objects.aggregate(yes=Sum("fit_yes"), no=Sum("fit_no"))
    return _fit(totals["yes"], totals["no"])


def recent_results():
    return list(
        QuizAttempt.objects.select_related("quiz", "outcome")
        .only("created_at", "fit", "quiz__title", "outcome__title")
        .order_by("-created_at")[:RECENT_RESULTS]
    )


def top_quizzes():
    rows = (
        Quiz.objects.filter(status=Quiz.Status.PUBLISHED)
        .values("pk", "title", "completion_count")
        .annotate(yes=Sum("outcomes__fit_yes"), no=Sum("outcomes__fit_no"))
        .order_by("-completion_count", "title")[:TOP_QUIZZES]
    )
    return [{**row, "fit": _fit(row["yes"], row["no"])} for row in rows]


def weak_outcomes():
    """Outcomes people most often say did not fit: candidates for a rewrite."""
    rows = (
        Outcome.objects.annotate(total=F("fit_yes") + F("fit_no"))
        .filter(total__gte=MIN_FIT_ANSWERS)
        .order_by(Cast("fit_yes", FloatField()) / F("total"), "-total")
        .values("quiz_id", "quiz__title", "title", "fit_yes", "fit_no")[:WEAK_OUTCOMES]
    )
    return [{**row, "fit": _fit(row["fit_yes"], row["fit_no"])} for row in rows]


def drafts():
    return list(
        Quiz.objects.filter(status=Quiz.Status.DRAFT)
        .order_by("-updated_at")
        .values("pk", "title", "question_count", "updated_at")[:6]
    )


def build():
    now = timezone.localtime()
    return {
        "quizzes": quiz_counts(),
        "results": result_counts(now),
        "ai": ai_summary(now),
        "fit": fit_overall(),
        "recent_results": recent_results(),
        "top_quizzes": top_quizzes(),
        "weak_outcomes": weak_outcomes(),
        "drafts": drafts(),
    }
