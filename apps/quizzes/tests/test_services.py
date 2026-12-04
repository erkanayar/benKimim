from io import StringIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import CommandError, call_command
from django.test import TestCase, override_settings

from apps.catalog.models import Quiz
from apps.quizzes import engine
from apps.quizzes.demo import BUILDERS
from apps.quizzes.models import Question
from apps.quizzes.services import (
    PublishError,
    build_snapshot,
    ensure_still_valid,
    publish_quiz,
    unpublish_quiz,
    validate_quiz,
)

from .factories import make_category, make_match_quiz, make_quiz, make_range_quiz, make_trait_quiz


class SnapshotTests(TestCase):
    def test_snapshot_query_count_is_fixed(self):
        quiz = make_match_quiz()
        # questions, options, weights (+trait join), traits, outcomes
        with self.assertNumQueries(5):
            snapshot = build_snapshot(quiz)
        self.assertEqual(len(snapshot.questions), 2)
        self.assertEqual(len(snapshot.outcomes), 2)

    def test_trait_snapshot_uses_keys(self):
        snapshot = build_snapshot(make_trait_quiz())
        self.assertEqual(snapshot.trait_keys, ("sosyal",))
        weights = [o.trait_weights for q in snapshot.questions for o in q.options]
        self.assertIn({"sosyal": 2}, weights)


class ValidationTests(TestCase):
    def test_valid_quizzes_of_every_strategy(self):
        for builder in (make_match_quiz, make_range_quiz, make_trait_quiz):
            with self.subTest(builder=builder.__name__):
                quiz = builder(title=builder.__name__)
                report = validate_quiz(quiz)
                self.assertEqual(report.errors, [])
                self.assertTrue(report.is_valid)

    def test_empty_quiz(self):
        report = validate_quiz(make_quiz(description=""))
        self.assertFalse(report.is_valid)
        self.assertTrue(any("soru" in e for e in report.errors))
        self.assertTrue(any("sonuç tipi" in e for e in report.errors))
        self.assertTrue(any("Açıklama" in w for w in report.warnings))

    def test_inactive_category_and_missing_texts(self):
        quiz = make_match_quiz(category=make_category(name="Pasif", is_active=False))
        quiz.short_description = " "
        quiz.cover_image = SimpleUploadedFile("c.png", b"x")
        outcome = quiz.outcomes.first()
        outcome.short_description = ""
        outcome.image = "x.png"
        outcome.save()
        errors = validate_quiz(quiz).errors
        self.assertEqual(len(errors), 5, errors)

    def test_question_with_one_option_skips_strategy_checks(self):
        quiz = make_match_quiz()
        Question.objects.create(quiz=quiz, text="Tek", order=9).options.create(text="a", order=1)
        errors = validate_quiz(quiz).errors
        self.assertEqual(len(errors), 1, errors)


class PublishTests(TestCase):
    def test_publish_and_unpublish(self):
        quiz = make_match_quiz()
        publish_quiz(quiz)
        quiz.refresh_from_db()
        self.assertEqual(quiz.status, Quiz.Status.PUBLISHED)
        first_published = quiz.published_at
        self.assertIsNotNone(first_published)

        unpublish_quiz(quiz)
        quiz.refresh_from_db()
        self.assertEqual(quiz.status, Quiz.Status.ARCHIVED)
        publish_quiz(quiz)
        quiz.refresh_from_db()
        self.assertEqual(quiz.published_at, first_published)

    def test_invalid_quiz_cannot_be_published(self):
        quiz = make_quiz()
        with self.assertRaises(PublishError) as ctx:
            publish_quiz(quiz)
        self.assertTrue(ctx.exception.report.errors)
        quiz.refresh_from_db()
        self.assertEqual(quiz.status, Quiz.Status.DRAFT)

    def test_live_quiz_broken_by_edit_goes_back_to_draft(self):
        quiz = make_match_quiz()
        publish_quiz(quiz)
        self.assertTrue(ensure_still_valid(quiz).is_valid)
        quiz.outcomes.last().delete()
        report = ensure_still_valid(quiz)
        self.assertFalse(report.is_valid)
        quiz.refresh_from_db()
        self.assertEqual(quiz.status, Quiz.Status.DRAFT)

    def test_ensure_still_valid_ignores_drafts(self):
        self.assertIsNone(ensure_still_valid(make_quiz()))


class SeedDemoTests(TestCase):
    def test_seed_creates_three_published_quizzes_once(self):
        out = StringIO()
        call_command("seed_demo", stdout=out)
        quizzes = Quiz.objects.filter(slug__in=[slug for slug, _ in BUILDERS])
        self.assertEqual(quizzes.count(), 3)
        self.assertEqual(
            set(quizzes.values_list("scoring_strategy", flat=True)),
            set(Quiz.ScoringStrategy.values),
        )
        self.assertTrue(all(q.status == Quiz.Status.PUBLISHED for q in quizzes))

        call_command("seed_demo", stdout=out)
        self.assertEqual(Quiz.objects.count(), 3)
        self.assertIn("skipped", out.getvalue())

    def test_demo_quizzes_score_end_to_end(self):
        call_command("seed_demo", "--draft", stdout=StringIO())
        for quiz in Quiz.objects.all():
            with self.subTest(quiz=quiz.slug):
                self.assertEqual(quiz.status, Quiz.Status.DRAFT)
                snapshot = build_snapshot(quiz)
                first = {q.id: q.options[0].id for q in snapshot.questions}
                last = {q.id: q.options[-1].id for q in snapshot.questions}
                outcome_ids = {o.id for o in snapshot.outcomes}
                self.assertIn(engine.score(snapshot, first).outcome_id, outcome_ids)
                self.assertIn(engine.score(snapshot, last).outcome_id, outcome_ids)

    @override_settings(DEMO_SEED_ALLOWED=False)
    def test_refuses_when_not_allowed(self):
        with self.assertRaises(CommandError):
            call_command("seed_demo", stdout=StringIO())
        self.assertFalse(Quiz.objects.exists())
