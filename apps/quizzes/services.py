"""Quiz content services: snapshot building, publish validation, publishing."""

from dataclasses import dataclass, field

from django.db import transaction
from django.db.models import Prefetch
from django.utils import timezone
from django.utils.translation import gettext as _

from apps.catalog.models import Quiz

from .engine import OptionData, OutcomeData, QuestionData, QuizSnapshot, get_strategy
from .models import Option, OptionWeight, Question, Trait

MIN_QUESTIONS = 1
MIN_OPTIONS = 2


def build_snapshot(quiz: Quiz) -> QuizSnapshot:
    """Load everything the engine needs in a fixed number of queries."""
    weights = Prefetch("weights", queryset=OptionWeight.objects.select_related("trait"))
    options = Prefetch("options", queryset=Option.objects.prefetch_related(weights))
    questions = Question.objects.filter(quiz=quiz).prefetch_related(options)
    traits = list(Trait.objects.filter(quiz=quiz).values_list("key", flat=True))

    question_data = []
    for question in questions:
        option_data = []
        for option in question.options.all():
            outcome_weights, trait_weights = {}, {}
            for weight in option.weights.all():
                if weight.outcome_id is not None:
                    outcome_weights[weight.outcome_id] = weight.weight
                else:
                    trait_weights[weight.trait.key] = weight.weight
            option_data.append(
                OptionData(
                    id=option.id,
                    points=option.points,
                    outcome_weights=outcome_weights,
                    trait_weights=trait_weights,
                )
            )
        question_data.append(QuestionData(id=question.id, options=tuple(option_data)))

    outcome_data = tuple(
        OutcomeData(
            id=outcome.id,
            title=outcome.title,
            tie_break_order=outcome.tie_break_order,
            min_score=outcome.min_score,
            max_score=outcome.max_score,
            target_profile=dict(outcome.target_profile or {}),
        )
        for outcome in quiz.outcomes.all()
    )
    return QuizSnapshot(
        strategy=quiz.scoring_strategy,
        questions=tuple(question_data),
        outcomes=outcome_data,
        trait_keys=tuple(traits),
    )


@dataclass
class ValidationReport:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def is_valid(self) -> bool:
        return not self.errors


class PublishError(Exception):
    def __init__(self, report: ValidationReport):
        super().__init__("; ".join(report.errors))
        self.report = report


def validate_quiz(quiz: Quiz) -> ValidationReport:
    """Everything that must hold before a quiz can be live."""
    report = ValidationReport()
    errors, warnings = report.errors, report.warnings

    if not quiz.category.is_active:
        errors.append(_("Testin kategorisi aktif değil."))
    if not quiz.short_description.strip():
        errors.append(_("Kısa açıklama boş olamaz."))
    if not quiz.description.strip():
        warnings.append(_("Açıklama boş; detay sayfası ve SEO için özgün bir metin önerilir."))
    if quiz.cover_image and not quiz.cover_alt.strip():
        errors.append(_("Kapak görselinin alternatif metni eksik."))
    if not quiz.cover_image:
        warnings.append(_("Kapak görseli yok; varsayılan marka görseli kullanılacak."))

    snapshot = build_snapshot(quiz)
    if len(snapshot.questions) < MIN_QUESTIONS:
        errors.append(_("Testte en az %(n)s soru olmalıdır.") % {"n": MIN_QUESTIONS})
    for index, question in enumerate(snapshot.questions, start=1):
        if len(question.options) < MIN_OPTIONS:
            errors.append(
                _("%(index)s. soruda en az %(n)s seçenek olmalıdır.")
                % {"index": index, "n": MIN_OPTIONS}
            )
    if not snapshot.outcomes:
        errors.append(_("Testte en az bir sonuç tipi olmalıdır."))
    for outcome in quiz.outcomes.all():
        if not outcome.short_description.strip():
            errors.append(
                _("“%(title)s” sonucunun kısa açıklaması boş.") % {"title": outcome.title}
            )
        if outcome.image and not outcome.image_alt.strip():
            errors.append(
                _("“%(title)s” sonucunun görsel alternatif metni eksik.") % {"title": outcome.title}
            )

    # Strategy rules only make sense once the basic structure is in place.
    structure_ok = (
        snapshot.questions
        and snapshot.outcomes
        and all(len(q.options) >= MIN_OPTIONS for q in snapshot.questions)
    )
    if structure_ok:
        strategy_errors, strategy_warnings = get_strategy(quiz.scoring_strategy).validate(snapshot)
        errors.extend(strategy_errors)
        warnings.extend(strategy_warnings)
    return report


@transaction.atomic
def publish_quiz(quiz: Quiz) -> ValidationReport:
    """Validate and publish; raises ``PublishError`` if the content is not valid."""
    report = validate_quiz(quiz)
    if not report.is_valid:
        raise PublishError(report)
    fields = ["status", "published_at", "updated_at"]
    if quiz.status != Quiz.Status.PUBLISHED:
        # Edits made while the quiz was offline do not bump the version (signals only bump
        # live quizzes), so going live gets a new one: caches keyed by version (play page,
        # scoring snapshot, AI comments) must not serve the content from before.
        quiz.version += 1
        fields.append("version")
    quiz.status = Quiz.Status.PUBLISHED
    if quiz.published_at is None:
        quiz.published_at = timezone.now()
    quiz.save(update_fields=fields)
    return report


def unpublish_quiz(quiz: Quiz) -> None:
    """Take a quiz offline. It is archived, not deleted, so past results keep working."""
    quiz.status = Quiz.Status.ARCHIVED
    quiz.save(update_fields=["status", "updated_at"])


def ensure_still_valid(quiz: Quiz) -> ValidationReport | None:
    """After editing a live quiz: if it became invalid, move it back to draft."""
    if not quiz.is_published:
        return None
    report = validate_quiz(quiz)
    if not report.is_valid:
        quiz.status = Quiz.Status.DRAFT
        quiz.save(update_fields=["status", "updated_at"])
    return report
