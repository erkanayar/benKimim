"""Pure scoring engine (no database access). See docs/ARCHITECTURE.md §5."""

from .base import (
    ENGINE_VERSION,
    InvalidAnswers,
    OptionData,
    OutcomeData,
    QuestionData,
    QuizSnapshot,
    ScoreResult,
    ScoringError,
    selected_options,
)
from .registry import get_strategy, register, strategy_keys


def score(snapshot: QuizSnapshot, answers: dict[int, int]) -> ScoreResult:
    """Score answers ``{question_id: option_id}`` with the quiz's strategy."""
    options = selected_options(snapshot, answers)
    return get_strategy(snapshot.strategy).score(snapshot, options)


__all__ = [
    "ENGINE_VERSION",
    "InvalidAnswers",
    "OptionData",
    "OutcomeData",
    "QuestionData",
    "QuizSnapshot",
    "ScoreResult",
    "ScoringError",
    "get_strategy",
    "register",
    "score",
    "selected_options",
    "strategy_keys",
]
