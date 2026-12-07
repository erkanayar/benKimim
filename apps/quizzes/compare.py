"""Comparing results with a friend (Faz 9).

The owner of a result shares ``/karsilastir/<code>/``. A friend who solves the same quiz
through it gets an attempt linked to the owner's. Both sides then see each other's outcome
type and a similarity percentage computed here from the stored score data. Answers are
never shown to the other side, and scores, weights or rules never reach the browser.
"""

import re
import secrets

from django.db.models import Max, Min
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext as _

from apps.catalog.models import Quiz
from apps.seo.meta import absolute_url

from .models import QuizAttempt

CODE_PATTERN = re.compile(r"^[A-Za-z0-9_-]{8,16}$")
MAX_FRIENDS = 20


def new_code() -> str:
    return secrets.token_urlsafe(9)  # 12 URL-safe characters, 72 random bits


def ensure_code(attempt: QuizAttempt) -> str:
    """Attempts made before this feature get their code the first time the owner looks."""
    if not attempt.compare_code:
        attempt.compare_code = new_code()
        QuizAttempt.objects.filter(pk=attempt.pk, compare_code__isnull=True).update(
            compare_code=attempt.compare_code
        )
        attempt.refresh_from_db(fields=["compare_code"])
    return attempt.compare_code


def _alive(queryset):
    return queryset.exclude(expires_at__lt=timezone.now())


def invite_attempt(code: str | None) -> QuizAttempt | None:
    """The live attempt behind an invite code, on a quiz that is still published."""
    if not code or not CODE_PATTERN.match(code):
        return None
    return (
        _alive(QuizAttempt.objects.filter(compare_code=code))
        .filter(quiz__status=Quiz.Status.PUBLISHED, quiz__category__is_active=True)
        .select_related("quiz", "quiz__category")
        .first()
    )


def inviter_for(quiz, code, owned_ids, user=None) -> QuizAttempt | None:
    """The attempt a new result should be compared with, or None.

    Ignored when the code is unknown, belongs to another quiz, or is the solver's own result
    (same browser session or same member), so nobody compares with themselves.
    """
    inviter = invite_attempt(code)
    if inviter is None or inviter.quiz_id != quiz.pk:
        return None
    if str(inviter.public_id) in owned_ids:
        return None
    if user is not None and inviter.user_id is not None and inviter.user_id == user.pk:
        return None
    return inviter


# --- similarity ------------------------------------------------------------------------


def _range_span(quiz) -> int:
    bounds = quiz.outcomes.aggregate(low=Min("min_score"), high=Max("max_score"))
    if bounds["low"] is None or bounds["high"] is None:
        return 0
    return bounds["high"] - bounds["low"]


def similarity(a: QuizAttempt, b: QuizAttempt) -> int | None:
    """0–100: how close two results of the same quiz are; None if it can't be told."""
    sa, sb = a.score_data or {}, b.score_data or {}
    strategy = a.quiz.scoring_strategy
    if strategy == Quiz.ScoringStrategy.TRAIT_PROFILE:
        ta, tb = sa.get("trait_scores") or {}, sb.get("trait_scores") or {}
        keys = set(ta) & set(tb)
        if not keys:
            return None
        gap = sum(abs(ta[k] - tb[k]) for k in keys) / len(keys)
        return round(100 - gap)
    if strategy == Quiz.ScoringStrategy.RANGE:
        pa, pb = sa.get("total_points"), sb.get("total_points")
        span = _range_span(a.quiz)
        if pa is None or pb is None or span <= 0:
            return None
        return round(100 * (1 - min(1, abs(pa - pb) / span)))
    # outcome_match: compare the share of points each outcome got (1 − total variation).
    oa, ob = sa.get("outcome_scores") or {}, sb.get("outcome_scores") or {}
    keys = set(oa) | set(ob)
    total_a = sum(max(0, oa.get(k, 0)) for k in keys)
    total_b = sum(max(0, ob.get(k, 0)) for k in keys)
    if not keys or total_a <= 0 or total_b <= 0:
        return None
    gap = sum(abs(max(0, oa.get(k, 0)) / total_a - max(0, ob.get(k, 0)) / total_b) for k in keys)
    return round(100 * (1 - gap / 2))


def verdict(percent: int | None, same_outcome: bool) -> str:
    if percent is None:
        return _("Aynı sonucu aldınız!") if same_outcome else _("Farklı sonuçlar aldınız.")
    if percent >= 80:
        return _("Neredeyse ikiz gibisiniz!")
    if percent >= 60:
        return _("Birbirinize epey benziyorsunuz.")
    if percent >= 40:
        return _("Hem benzer hem farklı yanlarınız var.")
    return _("Birbirinizi güzelce tamamlıyorsunuz.")


def _outcome(attempt: QuizAttempt) -> dict:
    outcome = attempt.outcome_snapshot.get("outcome", {})
    return {
        "title": outcome.get("title", ""),
        "slug": outcome.get("slug", ""),
        "image": outcome.get("image", {}),
    }


def _pair(mine: QuizAttempt, theirs: QuizAttempt) -> dict:
    percent = similarity(mine, theirs)
    same = mine.outcome_id is not None and mine.outcome_id == theirs.outcome_id
    return {
        "outcome": _outcome(theirs),
        "percent": percent,
        "same": same,
        "verdict": verdict(percent, same),
    }


def panel(attempt: QuizAttempt) -> dict:
    """What the owner's result page shows: the invite link, the friend this result was
    compared with (if it came from an invite) and the friends who answered the invite."""
    code = ensure_code(attempt)
    friend = None
    if attempt.compared_with_id:
        inviter = _alive(QuizAttempt.objects.filter(pk=attempt.compared_with_id)).first()
        if inviter is not None:
            inviter.quiz = attempt.quiz
            friend = _pair(attempt, inviter)
    friends = []
    for other in _alive(attempt.comparisons.all()).order_by("-created_at")[:MAX_FRIENDS]:
        other.quiz = attempt.quiz
        friends.append(_pair(attempt, other))
    return {
        "invite_url": absolute_url(reverse("quizzes:compare", args=[code])),
        "mine": _outcome(attempt),
        "friend": friend,
        "invited_but_gone": attempt.compared_with_id is not None and friend is None,
        "friends": friends,
        "guest": attempt.expires_at is not None,
    }
