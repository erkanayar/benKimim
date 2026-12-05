"""Load the approved launch content (apps/quizzes/content/*.json) into the database.

Categories are created or updated by slug. A quiz is created only when its slug is
new; an existing quiz is never touched here (live quizzes are edited in the admin, so
past results and admin edits are safe). Everything runs in one transaction: if any
quiz fails publish validation, nothing is written.
"""

import json
from dataclasses import dataclass, field
from pathlib import Path

from django.db import transaction

from apps.catalog.models import Category, Quiz

from .models import Option, OptionWeight, Outcome, Question, Trait
from .services import PublishError, publish_quiz, validate_quiz

CONTENT_DIR = Path(__file__).resolve().parent / "content"
CATEGORY_FIELDS = (
    "name",
    "description",
    "icon",
    "color",
    "sort_order",
    "seo_title",
    "seo_description",
)
QUIZ_FIELDS = {
    "title": "title",
    "short_description": "short_description",
    "description": "description",
    "strategy": "scoring_strategy",
    "result_layout": "result_layout",
    "ai_mode": "ai_mode",
    "content_type": "content_type_note",
    "estimated_minutes": "estimated_minutes",
    "is_featured": "is_featured",
    "seo_title": "seo_title",
    "seo_description": "seo_description",
}
OUTCOME_TEXT_FIELDS = ("short_description", "long_description")
OUTCOME_LIST_FIELDS = ("strengths", "improvements", "suggestions")


class ContentError(Exception):
    """The content files are malformed or a quiz does not pass publish validation."""


class _DryRun(Exception):
    """Raised inside the transaction to roll a dry run back."""


@dataclass
class LoadResult:
    categories_created: list[str] = field(default_factory=list)
    categories_updated: list[str] = field(default_factory=list)
    quizzes_created: list[Quiz] = field(default_factory=list)
    quizzes_skipped: list[str] = field(default_factory=list)
    warnings: dict[str, list[str]] = field(default_factory=dict)


def read_content(content_dir: Path = CONTENT_DIR) -> tuple[list[dict], list[dict]]:
    try:
        categories = json.loads((content_dir / "categories.json").read_text("utf-8"))
        quizzes = [
            json.loads(path.read_text("utf-8"))
            for path in sorted((content_dir / "quizzes").glob("*.json"))
        ]
    except (OSError, ValueError) as exc:
        raise ContentError(f"cannot read content: {exc}") from exc
    return categories, quizzes


def load_content(
    content_dir: Path = CONTENT_DIR, *, publish: bool = True, dry_run: bool = False
) -> LoadResult:
    categories, quizzes = read_content(content_dir)
    result = LoadResult()
    try:
        with transaction.atomic():
            by_slug = _load_categories(categories, result)
            for spec in quizzes:
                _load_quiz(spec, by_slug, result, publish=publish)
            if dry_run:
                raise _DryRun
    except _DryRun:
        pass
    return result


def _load_categories(specs: list[dict], result: LoadResult) -> dict[str, Category]:
    by_slug = {}
    for spec in specs:
        values = {name: spec[name] for name in CATEGORY_FIELDS if name in spec}
        category, created = Category.objects.update_or_create(slug=spec["slug"], defaults=values)
        (result.categories_created if created else result.categories_updated).append(category.slug)
        by_slug[category.slug] = category
    return by_slug


def _load_quiz(spec: dict, categories: dict, result: LoadResult, *, publish: bool) -> None:
    slug = spec["slug"]
    if Quiz.objects.filter(slug=slug).exists():
        result.quizzes_skipped.append(slug)
        return
    if spec["category"] not in categories:
        raise ContentError(f"{slug}: unknown category {spec['category']!r}")

    quiz = Quiz.objects.create(
        slug=slug,
        category=categories[spec["category"]],
        **{field: spec[key] for key, field in QUIZ_FIELDS.items() if key in spec},
    )
    traits = {
        item["key"]: Trait.objects.create(
            quiz=quiz,
            key=item["key"],
            name=item["name"],
            description=item.get("description", ""),
            order=order,
        )
        for order, item in enumerate(spec.get("traits", []), start=1)
    }
    outcomes = {
        item["key"]: Outcome.objects.create(
            quiz=quiz,
            slug=item["key"],
            title=item["title"],
            tie_break_order=order,
            min_score=item.get("min_score"),
            max_score=item.get("max_score"),
            target_profile=item.get("target_profile", {}),
            **{name: item.get(name, "") for name in OUTCOME_TEXT_FIELDS},
            **{name: item.get(name, []) for name in OUTCOME_LIST_FIELDS},
        )
        for order, item in enumerate(spec["outcomes"], start=1)
    }
    for q_order, item in enumerate(spec["questions"], start=1):
        question = Question.objects.create(quiz=quiz, text=item["text"], order=q_order)
        for o_order, (text, payload) in enumerate(item["options"], start=1):
            _create_option(quiz, question, o_order, text, payload, outcomes, traits)

    report = validate_quiz(quiz)
    if report.warnings:
        result.warnings[slug] = report.warnings
    if publish:
        try:
            publish_quiz(quiz)
        except PublishError as exc:
            raise ContentError(f"{slug}: {'; '.join(exc.report.errors)}") from exc
    elif not report.is_valid:
        raise ContentError(f"{slug}: {'; '.join(report.errors)}")
    result.quizzes_created.append(quiz)


def _create_option(quiz, question, order, text, payload, outcomes, traits) -> None:
    is_range = quiz.scoring_strategy == Quiz.ScoringStrategy.RANGE
    if is_range != isinstance(payload, int):
        raise ContentError(f"{quiz.slug}: option {text!r} has the wrong payload for the strategy")
    option = Option.objects.create(
        question=question, text=text, order=order, points=payload if is_range else 0
    )
    if is_range:
        return
    targets = traits if quiz.scoring_strategy == Quiz.ScoringStrategy.TRAIT_PROFILE else outcomes
    target_field = "trait" if targets is traits else "outcome"
    for key, weight in payload.items():
        if key not in targets:
            raise ContentError(f"{quiz.slug}: option {text!r} refers to unknown {key!r}")
        OptionWeight.objects.create(option=option, weight=weight, **{target_field: targets[key]})
