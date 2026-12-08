"""Engine data types and the strategy interface.

The engine is pure: it takes a ``QuizSnapshot`` (plain data built from the DB by
``apps.quizzes.services``) and never touches the database itself.
"""

from abc import ABC, abstractmethod
from dataclasses import asdict, dataclass, field

ENGINE_VERSION = 2  # 2: outcome_match percentages share the winner's denominator


class ScoringError(Exception):
    """The quiz content cannot produce a result (should be caught by publish validation)."""


class InvalidAnswers(ValueError):
    """Submitted answers do not match the quiz (missing, extra or foreign options)."""


@dataclass(frozen=True)
class OptionData:
    id: int
    points: int = 0
    outcome_weights: dict[int, int] = field(default_factory=dict)
    trait_weights: dict[str, int] = field(default_factory=dict)


@dataclass(frozen=True)
class QuestionData:
    id: int
    options: tuple[OptionData, ...]


@dataclass(frozen=True)
class OutcomeData:
    id: int
    title: str = ""
    tie_break_order: int = 0
    min_score: int | None = None
    max_score: int | None = None
    target_profile: dict[str, int] = field(default_factory=dict)


@dataclass(frozen=True)
class QuizSnapshot:
    strategy: str
    questions: tuple[QuestionData, ...]
    outcomes: tuple[OutcomeData, ...]
    trait_keys: tuple[str, ...] = ()


@dataclass
class ScoreResult:
    outcome_id: int
    total_points: int | None = None
    outcome_scores: dict[int, int] = field(default_factory=dict)
    trait_scores: dict[str, int] = field(default_factory=dict)
    match_percentages: list[dict] = field(default_factory=list)
    engine_version: int = ENGINE_VERSION

    def to_dict(self) -> dict:
        """JSON-safe form for ``QuizAttempt.score_data`` (JSON object keys are strings)."""
        data = asdict(self)
        data["outcome_scores"] = {str(k): v for k, v in self.outcome_scores.items()}
        return data


def tie_break_key(outcome: OutcomeData) -> tuple[int, int]:
    """Deterministic order among equal scores: tie_break_order, then id."""
    return (outcome.tie_break_order, outcome.id)


def round_half_up(value: float) -> int:
    return int(value + 0.5) if value >= 0 else -int(-value + 0.5)


def selected_options(snapshot: QuizSnapshot, answers: dict[int, int]) -> list[OptionData]:
    """Validate answers (every question exactly once, own options only) and resolve them."""
    question_ids = {q.id for q in snapshot.questions}
    unknown = set(answers) - question_ids
    if unknown:
        raise InvalidAnswers(f"unknown questions: {sorted(unknown)}")
    chosen = []
    for question in snapshot.questions:
        if question.id not in answers:
            raise InvalidAnswers(f"question {question.id} is not answered")
        option = next((o for o in question.options if o.id == answers[question.id]), None)
        if option is None:
            raise InvalidAnswers(f"option {answers[question.id]} is not in question {question.id}")
        chosen.append(option)
    return chosen


class BaseStrategy(ABC):
    """One scoring algorithm. Add a subclass and register it to add a strategy."""

    key: str

    @abstractmethod
    def score(self, snapshot: QuizSnapshot, options: list[OptionData]) -> ScoreResult:
        """Score already-validated selected options."""

    @abstractmethod
    def validate(self, snapshot: QuizSnapshot) -> tuple[list[str], list[str]]:
        """Strategy-specific publish checks → (errors, warnings), user-facing messages."""
