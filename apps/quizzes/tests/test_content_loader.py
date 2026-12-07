import json
import shutil
import tempfile
from io import StringIO
from pathlib import Path
from unittest import mock

from django.core.management import CommandError, call_command
from django.test import TestCase

from apps.catalog.models import Category, Quiz
from apps.quizzes.content_loader import CONTENT_DIR, ContentError, load_content, read_content
from apps.quizzes.engine import get_strategy
from apps.quizzes.models import Outcome
from apps.quizzes.services import build_snapshot, validate_quiz

BANNED = ("bilimsel", "psikolog", "teşhis", "kanıtlanmış", "garanti")
QUIZ_COUNT = 16  # 8 launch quizzes (Faz 7) + 8 from the growth pool (Faz 9)


def score_with(quiz: Quiz, pick) -> Outcome:
    """Score the quiz choosing, per question, the option ``pick(options)`` returns."""
    snapshot = build_snapshot(quiz)
    options = [pick(question.options) for question in snapshot.questions]
    result = get_strategy(quiz.scoring_strategy).score(snapshot, options)
    return Outcome.objects.get(pk=result.outcome_id)


class ContentFilesTests(TestCase):
    """The approved launch content itself (docs/DEVELOPMENT_PHASES.md Faz 7)."""

    def test_scope_matches_the_plan(self):
        categories, quizzes = read_content()
        self.assertEqual(len(categories), 6)
        self.assertEqual(len(quizzes), QUIZ_COUNT)
        strategies = {q["strategy"] for q in quizzes}
        self.assertEqual(strategies, {"range", "outcome_match", "trait_profile"})
        self.assertGreaterEqual(sum(q["ai_mode"] == "enrich" for q in quizzes), 2)

    def test_content_checklist(self):
        _categories, quizzes = read_content()
        for spec in quizzes:
            with self.subTest(spec["slug"]):
                self.assertGreaterEqual(len(spec["description"].split()), 120)
                self.assertLessEqual(len(spec["seo_title"]), 70)
                self.assertLessEqual(len(spec["seo_description"]), 160)
                text = json.dumps(spec, ensure_ascii=False).lower()
                for word in BANNED:
                    self.assertNotIn(word, text)
        titles = [spec["title"] for spec in quizzes]
        self.assertEqual(len(titles), len(set(titles)))


class LoadContentTests(TestCase):
    def test_loads_and_publishes_everything(self):
        result = load_content()
        self.assertEqual(len(result.categories_created), 6)
        self.assertEqual(len(result.quizzes_created), QUIZ_COUNT)
        self.assertEqual(Quiz.objects.filter(status=Quiz.Status.PUBLISHED).count(), QUIZ_COUNT)
        for quiz in Quiz.objects.all():
            with self.subTest(quiz.slug):
                self.assertTrue(validate_quiz(quiz).is_valid)
                self.assertGreaterEqual(quiz.question_count, 8)
                self.assertIsNotNone(quiz.published_at)
        enriched = set(
            Quiz.objects.filter(ai_mode=Quiz.AIMode.ENRICH).values_list("slug", flat=True)
        )
        self.assertEqual(
            enriched,
            {
                "enerjini-nereden-topluyorsun",
                "calisma-tarzin-nasil",
                "iletisim-tarzin-ne",
                "stres-aninda-nasil-birisin",
                "karar-verirken-nasil-dusunursun",
            },
        )

    def test_fields_and_weights_are_mapped(self):
        load_content()
        coffee = Quiz.objects.get(slug="hangi-kahve-tursun")
        self.assertEqual(coffee.category.slug, "eglence")
        self.assertEqual(coffee.content_type_note, Quiz.ContentType.ENTERTAINMENT)
        self.assertEqual(coffee.result_layout, Quiz.ResultLayout.MATCH_LIST)
        self.assertTrue(coffee.is_featured)
        self.assertEqual(score_with(coffee, lambda options: options[0]).slug, "espresso")

        curious = Quiz.objects.get(slug="ne-kadar-meraklisin")
        top = score_with(curious, lambda options: max(options, key=lambda o: o.points))
        self.assertEqual(top.slug, "bitmeyen-soru-isareti")
        self.assertEqual(top.min_score, 10)
        bottom = score_with(curious, lambda options: min(options, key=lambda o: o.points))
        self.assertEqual(bottom.slug, "secici-merakli")

        energy = Quiz.objects.get(slug="enerjini-nereden-topluyorsun")
        self.assertEqual(list(energy.traits.values_list("key", flat=True)), ["insan", "tempo"])
        self.assertEqual(score_with(energy, lambda options: options[0]).slug, "sahne-isigi")
        outcome = energy.outcomes.get(slug="sessiz-liman")
        self.assertEqual(len(outcome.strengths), 3)
        self.assertTrue(outcome.long_description)

    def test_second_run_skips_quizzes_and_updates_categories(self):
        load_content()
        Category.objects.filter(slug="eglence").update(name="Eski ad")
        quiz = Quiz.objects.get(slug="hangi-kahve-tursun")
        Quiz.objects.filter(pk=quiz.pk).update(title="Admin'de düzenlendi")

        result = load_content()
        self.assertEqual(len(result.quizzes_created), 0)
        self.assertEqual(len(result.quizzes_skipped), QUIZ_COUNT)
        self.assertEqual(len(result.categories_updated), 6)
        self.assertEqual(Category.objects.get(slug="eglence").name, "Eğlence")
        quiz.refresh_from_db()
        self.assertEqual(quiz.title, "Admin'de düzenlendi")
        self.assertEqual(quiz.questions.count(), 8)

    def test_dry_run_writes_nothing(self):
        result = load_content(dry_run=True)
        self.assertEqual(len(result.quizzes_created), QUIZ_COUNT)
        self.assertFalse(Quiz.objects.exists())
        self.assertFalse(Category.objects.exists())

    def test_draft_mode(self):
        load_content(publish=False)
        self.assertFalse(Quiz.objects.exclude(status=Quiz.Status.DRAFT).exists())


class BrokenContentTests(TestCase):
    """A bad file must roll back the whole load."""

    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)
        shutil.copytree(CONTENT_DIR, self.dir, dirs_exist_ok=True)

    def edit(self, slug, change):
        path = self.dir / "quizzes" / f"{slug}.json"
        spec = json.loads(path.read_text("utf-8"))
        change(spec)
        path.write_text(json.dumps(spec, ensure_ascii=False), "utf-8")

    def assert_rolled_back(self, message):
        with self.assertRaisesMessage(ContentError, message):
            load_content(self.dir)
        self.assertFalse(Quiz.objects.exists())
        self.assertFalse(Category.objects.exists())

    def test_invalid_quiz_rolls_back_everything(self):
        def break_ranges(spec):
            spec["outcomes"][-1]["max_score"] = 12  # totals 13–16 uncovered

        self.edit("ne-kadar-nostaljiksin", break_ranges)
        self.assert_rolled_back("ne-kadar-nostaljiksin")

    def test_unknown_weight_target(self):
        self.edit(
            "hangi-kahve-tursun",
            lambda spec: spec["questions"][0]["options"][0].__setitem__(1, {"mocha": 2}),
        )
        self.assert_rolled_back("unknown 'mocha'")

    def test_wrong_payload_type(self):
        self.edit(
            "ne-kadar-meraklisin",
            lambda spec: spec["questions"][0]["options"][0].__setitem__(1, {"x": 1}),
        )
        self.assert_rolled_back("wrong payload")

    def test_unknown_category(self):
        self.edit("hangi-kahve-tursun", lambda spec: spec.__setitem__("category", "yok"))
        self.assert_rolled_back("unknown category")

    def test_malformed_json(self):
        (self.dir / "quizzes" / "bozuk.json").write_text("{", "utf-8")
        self.assert_rolled_back("cannot read content")


class CommandTests(TestCase):
    def test_command_output(self):
        out = StringIO()
        call_command("load_content", stdout=out)
        self.assertIn("categories: 6 created, 0 updated", out.getvalue())
        self.assertIn("created: hangi-kahve-tursun (Yayında)", out.getvalue())
        out = StringIO()
        call_command("load_content", stdout=out)
        self.assertIn("exists, skipped: hangi-kahve-tursun", out.getvalue())

    def test_dry_run_flag(self):
        out = StringIO()
        call_command("load_content", "--dry-run", stdout=out)
        self.assertIn("[dry run, rolled back]", out.getvalue())
        self.assertFalse(Quiz.objects.exists())

    def test_error_becomes_command_error(self):
        with (
            mock.patch(
                "apps.quizzes.management.commands.load_content.load_content",
                side_effect=ContentError("boom"),
            ),
            self.assertRaisesMessage(CommandError, "Nothing was written. boom"),
        ):
            call_command("load_content")
