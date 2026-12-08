"""Load the approved launch content (apps/quizzes/content/*.json) into the database.

Categories are created or updated by slug. A quiz is created only when its slug is
new; an existing quiz is never touched here (live quizzes are edited in the admin, so
past results and admin edits are safe). Everything runs in one transaction: if any
quiz fails publish validation, nothing is written.

Images live in ``content/images/<quiz slug>/``: ``cover.webp`` and one
``<outcome key>.webp`` per outcome (made by ``manage.py build_content_images``); their
alt texts are ``cover_alt`` / ``image_alt`` in the quiz JSON. Every file and alt text
is checked before anything is written. With ``fill_images`` an existing quiz gets the
images it is missing; an image already set (e.g. uploaded in the admin) is never
replaced. ``rebuild`` names existing quizzes whose questions and outcomes are rebuilt
from the JSON (more outcomes or questions than ``sync_questions`` can change); past
results keep their own snapshots. Storage uploads are not transactional: a failure after
the checks can leave unused files in the bucket, but no database rows.
"""

import json
import uuid
from collections.abc import Collection
from dataclasses import dataclass, field
from pathlib import Path

from django.core.files.base import ContentFile
from django.db import transaction
from PIL import Image, UnidentifiedImageError

from apps.catalog.models import Category, Quiz
from apps.core.images import ALLOWED_FORMATS, MAX_IMAGE_BYTES

from .models import Option, OptionWeight, Outcome, Question, Trait
from .services import PublishError, publish_quiz, validate_quiz

CONTENT_DIR = Path(__file__).resolve().parent / "content"
IMAGE_DIR_NAME = "images"
COVER_NAME = "cover"
ALT_MAX_LENGTH = 150  # Quiz.cover_alt / Outcome.image_alt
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
    quizzes_synced: list[str] = field(default_factory=list)
    quizzes_rebuilt: list[str] = field(default_factory=list)
    images_added: list[str] = field(default_factory=list)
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


@dataclass
class QuizImages:
    cover: tuple[Path, str] | None = None
    outcomes: dict[str, tuple[Path, str]] = field(default_factory=dict)


def collect_images(spec: dict, content_dir: Path = CONTENT_DIR) -> QuizImages:
    """Pair the quiz's image files with their alt texts; raise ContentError on any gap."""
    slug = spec["slug"]
    folder = content_dir / IMAGE_DIR_NAME / slug
    files = {path.stem: path for path in folder.iterdir()} if folder.is_dir() else {}
    wanted = {COVER_NAME: spec.get("cover_alt", "")}
    wanted |= {item["key"]: item.get("image_alt", "") for item in spec["outcomes"]}
    unknown = sorted(set(files) - set(wanted))
    if unknown:
        raise ContentError(f"{slug}: image files without a quiz part: {', '.join(unknown)}")

    images = QuizImages()
    for name, alt in wanted.items():
        path, alt = files.get(name), alt.strip()
        if path is None:
            if alt:
                raise ContentError(f"{slug}/{name}: alt text given but no image file")
            continue
        if not alt:
            raise ContentError(f"{slug}/{name}: image needs an alt text")
        if len(alt) > ALT_MAX_LENGTH:
            raise ContentError(f"{slug}/{name}: alt text is longer than {ALT_MAX_LENGTH}")
        _check_image_file(path, f"{slug}/{name}")
        if name == COVER_NAME:
            images.cover = (path, alt)
        else:
            images.outcomes[name] = (path, alt)
    return images


def _check_image_file(path: Path, label: str) -> None:
    if path.stat().st_size > MAX_IMAGE_BYTES:
        raise ContentError(f"{label}: image is larger than {MAX_IMAGE_BYTES // 2**20} MB")
    try:
        with Image.open(path) as image:
            fmt = image.format
            image.verify()
    except (UnidentifiedImageError, OSError, SyntaxError) as exc:
        raise ContentError(f"{label}: not a valid image") from exc
    if fmt not in ALLOWED_FORMATS:
        raise ContentError(f"{label}: only JPEG, PNG or WebP images are allowed")


def _image_upload(path: Path, prefix: str) -> ContentFile:
    """A fresh, non-guessable storage name (like admin uploads) with a readable prefix."""
    return ContentFile(path.read_bytes(), name=f"{prefix}-{uuid.uuid4().hex[:12]}{path.suffix}")


def load_content(
    content_dir: Path = CONTENT_DIR,
    *,
    publish: bool = True,
    dry_run: bool = False,
    fill_images: bool = False,
    sync_questions: bool = False,
    replace_images: bool = False,
    rebuild: Collection[str] = (),
) -> LoadResult:
    categories, quizzes = read_content(content_dir)
    unknown = sorted(set(rebuild) - {spec["slug"] for spec in quizzes})
    if unknown:
        raise ContentError(f"cannot rebuild, no such quiz in the content: {', '.join(unknown)}")
    images = {spec["slug"]: collect_images(spec, content_dir) for spec in quizzes}
    result = LoadResult()
    # A dry run checks the image files but uploads nothing (storage is not transactional).
    upload = not dry_run
    try:
        with transaction.atomic():
            by_slug = _load_categories(categories, result)
            for spec in quizzes:
                _load_quiz(
                    spec,
                    by_slug,
                    images[spec["slug"]],
                    result,
                    publish=publish,
                    upload=upload,
                    fill_images=fill_images,
                    sync_questions=sync_questions,
                    replace_images=replace_images,
                    rebuild=spec["slug"] in rebuild,
                )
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


def _load_quiz(
    spec: dict,
    categories: dict,
    images: QuizImages,
    result: LoadResult,
    *,
    publish: bool,
    upload: bool,
    fill_images: bool,
    sync_questions: bool = False,
    replace_images: bool = False,
    rebuild: bool = False,
) -> None:
    slug = spec["slug"]
    existing = Quiz.objects.filter(slug=slug).first()
    if existing is not None and rebuild:
        _rebuild_quiz(existing, spec, categories, images, result, upload=upload)
        return
    if existing is not None:
        if sync_questions and _sync_questions(existing, spec):
            result.quizzes_synced.append(slug)
        else:
            result.quizzes_skipped.append(slug)
        if fill_images or replace_images:
            _fill_images(existing, images, result, upload=upload, replace=replace_images)
        return
    if spec["category"] not in categories:
        raise ContentError(f"{slug}: unknown category {spec['category']!r}")

    cover = {}
    if images.cover:
        path, alt = images.cover
        result.images_added.append(f"{slug}/{COVER_NAME}")
        cover = {"cover_alt": alt}
        if upload:
            cover["cover_image"] = _image_upload(path, slug)
    quiz = Quiz.objects.create(
        slug=slug,
        category=categories[spec["category"]],
        **{field: spec[key] for key, field in QUIZ_FIELDS.items() if key in spec},
        **cover,
    )
    traits = _create_traits(quiz, spec)
    outcomes = {
        item["key"]: Outcome.objects.create(
            quiz=quiz,
            slug=item["key"],
            **_outcome_values(item, order),
            **_outcome_image(slug, item["key"], images, result, upload=upload),
        )
        for order, item in enumerate(spec["outcomes"], start=1)
    }
    _create_questions(quiz, spec, outcomes, traits)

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


def _create_traits(quiz: Quiz, spec: dict) -> dict:
    return {
        item["key"]: Trait.objects.create(
            quiz=quiz,
            key=item["key"],
            name=item["name"],
            description=item.get("description", ""),
            order=order,
        )
        for order, item in enumerate(spec.get("traits", []), start=1)
    }


def _outcome_values(item: dict, order: int) -> dict:
    return {
        "title": item["title"],
        "tie_break_order": order,
        "min_score": item.get("min_score"),
        "max_score": item.get("max_score"),
        "target_profile": item.get("target_profile", {}),
        **{name: item.get(name, "") for name in OUTCOME_TEXT_FIELDS},
        **{name: item.get(name, []) for name in OUTCOME_LIST_FIELDS},
    }


def _create_questions(quiz: Quiz, spec: dict, outcomes: dict, traits: dict) -> None:
    for q_order, item in enumerate(spec["questions"], start=1):
        question = Question.objects.create(quiz=quiz, text=item["text"], order=q_order)
        for o_order, (text, payload) in enumerate(item["options"], start=1):
            _create_option(quiz, question, o_order, text, payload, outcomes, traits)


def _rebuild_quiz(
    quiz: Quiz, spec: dict, categories: dict, images: QuizImages, result: LoadResult, *, upload
) -> None:
    """Make an existing quiz match its JSON: quiz fields, outcomes, traits, questions and
    images. For widening a live quiz (more outcomes, more questions), which
    ``_sync_questions`` cannot do.

    Outcomes are matched by key: a kept key keeps its row (and its "did it fit?" totals),
    a new key is created, a key no longer in the JSON is deleted. Questions, options and
    traits are recreated. Past results keep their answer and outcome snapshots; one whose
    outcome was deleted loses only the link (SET_NULL). The quiz keeps its status and gets
    a new version, so old progress and cached AI comments no longer apply.
    """
    if spec["category"] not in categories:
        raise ContentError(f"{quiz.slug}: unknown category {spec['category']!r}")
    for key, model_field in QUIZ_FIELDS.items():
        if key in spec:
            setattr(quiz, model_field, spec[key])
    quiz.category = categories[spec["category"]]
    if images.cover:
        path, quiz.cover_alt = images.cover
        result.images_added.append(f"{quiz.slug}/{COVER_NAME}")
        if upload:
            quiz.cover_image = _image_upload(path, quiz.slug)
    quiz.save()  # a new cover also gets its 480/960/1440 px copies

    quiz.questions.all().delete()  # options and weights go with them
    quiz.traits.all().delete()
    traits = _create_traits(quiz, spec)
    kept = {outcome.slug: outcome for outcome in quiz.outcomes.all()}
    wanted = {item["key"] for item in spec["outcomes"]}
    for slug, outcome in kept.items():
        if slug not in wanted:
            outcome.delete()
    outcomes = {}
    for order, item in enumerate(spec["outcomes"], start=1):
        outcome = kept.get(item["key"]) or Outcome(quiz=quiz, slug=item["key"])
        for name, value in _outcome_values(item, order).items():
            setattr(outcome, name, value)
        # Always the content file's image: a kept outcome's old file stays in storage
        # for the past results that point at it.
        image = _outcome_image(quiz.slug, item["key"], images, result, upload=upload)
        for name, value in image.items():
            setattr(outcome, name, value)
        outcome.save()
        outcomes[item["key"]] = outcome
    _create_questions(quiz, spec, outcomes, traits)

    report = validate_quiz(quiz)
    if not report.is_valid:
        raise ContentError(f"{quiz.slug}: {'; '.join(report.errors)}")
    if report.warnings:
        result.warnings[quiz.slug] = report.warnings
    quiz.bump_version_if_published()
    result.quizzes_rebuilt.append(quiz.slug)


def _sync_questions(quiz: Quiz, spec: dict) -> bool:
    """Bring an existing quiz's question and option texts, points, weights and AI mode in
    line with its JSON. Questions and options are matched by order; options may be added
    or removed, questions may not (that would change the quiz too much to edit in place).
    Only what differs is saved, so an unchanged quiz keeps its version. True if changed.
    Past results are unaffected: they keep their own answer and outcome snapshots.
    """
    questions = list(quiz.questions.order_by("order").prefetch_related("options__weights"))
    if len(questions) != len(spec["questions"]):
        raise ContentError(f"{quiz.slug}: question count differs; sync cannot add or remove")
    outcomes = {item.slug: item for item in quiz.outcomes.all()}
    traits = {item.key: item for item in quiz.traits.all()}
    changed = False
    if spec.get("ai_mode", quiz.ai_mode) != quiz.ai_mode:
        quiz.ai_mode = spec["ai_mode"]
        quiz.save(update_fields=["ai_mode", "updated_at"])
        changed = True
    for question, item in zip(questions, spec["questions"], strict=True):
        if question.text != item["text"]:
            question.text = item["text"]
            question.save(update_fields=["text", "updated_at"])
            changed = True
        options = sorted(question.options.all(), key=lambda option: option.order)
        for o_order, (text, payload) in enumerate(item["options"], start=1):
            option = options[o_order - 1] if o_order <= len(options) else None
            if option is None:
                _create_option(quiz, question, o_order, text, payload, outcomes, traits)
                changed = True
            else:
                changed |= _sync_option(quiz, option, text, payload, outcomes, traits)
        for option in options[len(item["options"]) :]:
            option.delete()
            changed = True
    if changed:
        report = validate_quiz(quiz)
        if not report.is_valid:
            raise ContentError(f"{quiz.slug}: {'; '.join(report.errors)}")
    return changed


def _sync_option(quiz, option, text, payload, outcomes, traits) -> bool:
    is_range = quiz.scoring_strategy == Quiz.ScoringStrategy.RANGE
    if is_range != isinstance(payload, int):
        raise ContentError(f"{quiz.slug}: option {text!r} has the wrong payload for the strategy")
    changed = False
    points = payload if is_range else 0
    if (option.text, option.points) != (text, points):
        option.text, option.points = text, points
        option.save(update_fields=["text", "points", "updated_at"])
        changed = True
    if is_range:
        return changed
    targets = traits if quiz.scoring_strategy == Quiz.ScoringStrategy.TRAIT_PROFILE else outcomes
    target_field = "trait" if targets is traits else "outcome"
    for key in payload:
        if key not in targets:
            raise ContentError(f"{quiz.slug}: option {text!r} refers to unknown {key!r}")
    current = {
        getattr(weight, f"{target_field}_id"): weight.weight for weight in option.weights.all()
    }
    wanted = {targets[key].pk: weight for key, weight in payload.items()}
    if current != wanted:
        option.weights.all().delete()
        for key, weight in payload.items():
            OptionWeight.objects.create(
                option=option, weight=weight, **{target_field: targets[key]}
            )
        changed = True
    return changed


def _outcome_image(slug, key, images: QuizImages, result: LoadResult, *, upload: bool) -> dict:
    if key not in images.outcomes:
        return {}
    path, alt = images.outcomes[key]
    result.images_added.append(f"{slug}/{key}")
    values = {"image_alt": alt}
    if upload:
        values["image"] = _image_upload(path, f"{slug}-{key}")
    return values


def _fill_images(
    quiz: Quiz, images: QuizImages, result: LoadResult, *, upload: bool, replace: bool = False
) -> None:
    """Add the images an existing quiz is missing; with ``replace`` also swap the ones it
    has for the files in the content folder (sharper re-renders).

    Replaced files stay in storage: past results keep the outcome image URL in their
    snapshot. Outcome images are set with an UPDATE so the quiz version does not change.
    """
    if images.cover and (replace or not quiz.cover_image):
        path, alt = images.cover
        result.images_added.append(f"{quiz.slug}/{COVER_NAME}")
        if upload:
            quiz.cover_image = _image_upload(path, quiz.slug)
            quiz.cover_alt = alt
            quiz.save()  # also builds the 480/960/1440 px WebP copies
    for outcome in quiz.outcomes.all():
        if outcome.slug not in images.outcomes or (outcome.image and not replace):
            continue
        path, alt = images.outcomes[outcome.slug]
        result.images_added.append(f"{quiz.slug}/{outcome.slug}")
        if upload and outcome.image:
            field = Outcome._meta.get_field("image")
            upload_file = _image_upload(path, f"{quiz.slug}-{outcome.slug}")
            name = field.generate_filename(outcome, upload_file.name)
            name = field.storage.save(name, upload_file, max_length=field.max_length)
            Outcome.objects.filter(pk=outcome.pk).update(image=name, image_alt=alt)
        elif upload:
            outcome.image = _image_upload(path, f"{quiz.slug}-{outcome.slug}")
            outcome.image_alt = alt
            outcome.save()  # a published quiz's version goes up (signals)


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
