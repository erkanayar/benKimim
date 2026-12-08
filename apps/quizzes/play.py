"""Solving a quiz: display data, answer validation, scoring and attempts.

Scoring happens only here (backend). The play page receives question/option texts and
ids, never points, weights or outcome rules (docs/ARCHITECTURE.md §5.4).
"""

import hashlib
import json
from datetime import timedelta

from django.conf import settings
from django.core.cache import cache
from django.db import transaction
from django.db.models import F, Prefetch
from django.utils import timezone
from django.utils.translation import gettext as _

from apps.catalog.models import Quiz

from . import compare, engine
from .models import Option, Outcome, Question, QuizAttempt, Trait
from .services import build_snapshot

CACHE_TIMEOUT = 60 * 60
SESSION_KEY = "attempts"
SESSION_MAX_ATTEMPTS = 50
TOP_MATCHES = 3


def _version_key(quiz: Quiz, name: str) -> str:
    return f"quiz:{quiz.pk}:v{quiz.version}:{name}"


def published_quiz(slug: str) -> Quiz | None:
    return (
        Quiz.objects.filter(slug=slug, status=Quiz.Status.PUBLISHED, category__is_active=True)
        .select_related("category")
        .first()
    )


def play_questions(quiz: Quiz) -> list[Question]:
    """Questions with options for the play page; cached per quiz version."""
    key = _version_key(quiz, "questions")
    questions = cache.get(key)
    if questions is None:
        options = Prefetch("options", queryset=Option.objects.order_by("order", "id"))
        questions = list(quiz.questions.order_by("order", "id").prefetch_related(options))
        cache.set(key, questions, CACHE_TIMEOUT)
    return questions


def _snapshot(quiz: Quiz):
    key = _version_key(quiz, "snapshot")
    snapshot = cache.get(key)
    if snapshot is None:
        snapshot = build_snapshot(quiz)
        cache.set(key, snapshot, CACHE_TIMEOUT)
    return snapshot


class SubmissionError(Exception):
    """A user-facing problem with submitted answers."""

    def __init__(self, code: str, message: str, question_id: int | None = None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.question_id = question_id


def parse_answers(data) -> dict[int, int]:
    """Read ``q<question_id>=<option_id>`` fields; anything else is ignored."""
    answers = {}
    for name, value in data.items():
        digits = name[1:]
        # ASCII 0-9 only: str.isdigit() also accepts "²", which int() rejects.
        if not name.startswith("q") or not (digits.isascii() and digits.isdecimal()):
            continue
        question_id = int(digits)
        try:
            answers[question_id] = int(value)
        except TypeError, ValueError:
            raise SubmissionError("invalid", _("Cevaplardan biri geçersiz."), question_id) from None
    return answers


def check_answers(quiz: Quiz, version, answers: dict[int, int]) -> None:
    """Version and completeness checks with the first question to go back to."""
    if str(version) != str(quiz.version):
        raise SubmissionError("stale", _("Bu test sen çözerken güncellendi. Lütfen baştan başla."))
    for question in play_questions(quiz):
        option_ids = {option.id for option in question.options.all()}
        if question.id not in answers:
            raise SubmissionError(
                "missing", _("Lütfen bu soruyu cevapla."), question_id=question.id
            )
        if answers[question.id] not in option_ids:
            raise SubmissionError(
                "invalid", _("Bu soru için geçersiz bir seçenek gönderildi."), question.id
            )
    known = {question.id for question in play_questions(quiz)}
    if set(answers) - known:
        raise SubmissionError("invalid", _("Cevaplar bu teste ait değil."))


def answers_hash(quiz: Quiz, answers: dict[int, int]) -> str:
    payload = json.dumps([quiz.pk, quiz.version, sorted(answers.items())])
    return hashlib.sha256(payload.encode()).hexdigest()


def _result_snapshot(quiz: Quiz, result: engine.ScoreResult) -> dict:
    """Everything the result page shows, frozen so later edits do not change it."""
    outcomes = {outcome.id: outcome for outcome in quiz.outcomes.all()}
    outcome = outcomes[result.outcome_id]
    data = {
        "outcome": {
            "id": outcome.id,
            "slug": outcome.slug,
            "title": outcome.title,
            "short_description": outcome.short_description,
            "long_description": outcome.long_description,
            "image": {"url": outcome.image.url, "alt": outcome.image_alt} if outcome.image else {},
            "strengths": list(outcome.strengths or []),
            "improvements": list(outcome.improvements or []),
            "suggestions": list(outcome.suggestions or []),
        },
        "matches": [],
        "traits": [],
    }
    ranked = sorted(result.match_percentages, key=lambda m: -m["percent"])[:TOP_MATCHES]
    for match in ranked:
        matched = outcomes.get(match["outcome_id"])
        if matched is not None:
            data["matches"].append(
                {"title": matched.title, "slug": matched.slug, "percent": match["percent"]}
            )
    if result.trait_scores:
        names = dict(Trait.objects.filter(quiz=quiz).values_list("key", "name"))
        data["traits"] = [
            {"key": key, "name": names.get(key, key), "score": score}
            for key, score in result.trait_scores.items()
        ]
    return data


def _answer_snapshot(quiz: Quiz, answers: dict[int, int]) -> list[dict]:
    rows = []
    for question in play_questions(quiz):
        option = next(o for o in question.options.all() if o.id == answers[question.id])
        rows.append(
            {
                "question_id": question.id,
                "option_id": option.id,
                "question": question.text,
                "option": option.text,
            }
        )
    return rows


def complete_quiz(
    quiz: Quiz,
    version,
    answers: dict[int, int],
    client_key: str,
    user=None,
    compared_with: QuizAttempt | None = None,
) -> QuizAttempt:
    """Validate, score and store an attempt; bump the quiz's completion counter.

    A member's attempt is theirs and does not expire; a guest's lasts ATTEMPT_RETENTION_DAYS.
    ``compared_with`` is the friend's result when this one was solved through an invite.
    """
    check_answers(quiz, version, answers)
    try:
        result = engine.score(_snapshot(quiz), answers)
    except engine.InvalidAnswers as exc:  # defensive: check_answers covers these cases
        raise SubmissionError("invalid", _("Cevaplar bu teste uymuyor.")) from exc
    with transaction.atomic():
        attempt = QuizAttempt.objects.create(
            quiz=quiz,
            quiz_version=quiz.version,
            outcome_id=result.outcome_id,
            answers=_answer_snapshot(quiz, answers),
            score_data=result.to_dict(),
            outcome_snapshot=_result_snapshot(quiz, result),
            answers_hash=answers_hash(quiz, answers),
            client_key=client_key,
            user=user,
            compare_code=compare.new_code(),
            compared_with=compared_with,
            expires_at=None
            if user
            else timezone.now() + timedelta(days=settings.ATTEMPT_RETENTION_DAYS),
        )
        Quiz.objects.filter(pk=quiz.pk).update(completion_count=F("completion_count") + 1)
    return attempt


def remember_attempt(session, attempt: QuizAttempt) -> None:
    """Record ownership in the (guest) session; the UUID alone never grants access."""
    owned = [value for value in session.get(SESSION_KEY, []) if value != str(attempt.public_id)]
    owned.append(str(attempt.public_id))
    session[SESSION_KEY] = owned[-SESSION_MAX_ATTEMPTS:]


def owned_attempt(session, public_id, user=None) -> QuizAttempt | None:
    """The attempt if this browser session made it or the signed-in member owns it."""
    attempts = QuizAttempt.objects.filter(public_id=public_id)
    if str(public_id) not in session.get(SESSION_KEY, []):
        if user is None or not user.is_authenticated:
            return None
        attempts = attempts.filter(user=user)
    return (
        attempts.exclude(expires_at__lt=timezone.now())
        .select_related("quiz", "quiz__category")
        .first()
    )


def public_outcome(quiz: Quiz, outcome_slug: str) -> Outcome | None:
    return Outcome.objects.filter(quiz=quiz, slug=outcome_slug).first()
