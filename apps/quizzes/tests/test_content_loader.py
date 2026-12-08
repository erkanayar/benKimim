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
QUIZ_COUNT = 25  # 8 launch quizzes (Faz 7) + 17 from the growth pool (Faz 9)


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
        # Every quiz offers the AI comment (2026-12-08); it is still made only on request.
        self.assertTrue(all(q["ai_mode"] == "enrich" for q in quizzes))

    def test_most_questions_offer_five_options(self):
        # Wider choice so more people find their own answer (2026-12-08). The zodiac quiz's
        # modality questions keep 4: three modalities and one "it depends" answer.
        _categories, quizzes = read_content()
        for spec in quizzes:
            with self.subTest(spec["slug"]):
                counts = [len(question["options"]) for question in spec["questions"]]
                self.assertTrue(all(4 <= count <= 5 for count in counts), counts)
                self.assertGreaterEqual(counts.count(5), 6)
                texts = [o[0] for question in spec["questions"] for o in question["options"]]
                self.assertEqual(len(texts), len(set(texts)))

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
        self.assertFalse(Quiz.objects.exclude(ai_mode=Quiz.AIMode.ENRICH).exists())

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


class SyncQuestionsTests(TestCase):
    """--sync-questions brings an existing quiz's options in line with its JSON."""

    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)
        shutil.copytree(CONTENT_DIR, self.dir, dirs_exist_ok=True)
        load_content(self.dir)
        self.quiz = Quiz.objects.get(slug="hangi-kahve-tursun")

    def edit(self, change, slug="hangi-kahve-tursun"):
        path = self.dir / "quizzes" / f"{slug}.json"
        spec = json.loads(path.read_text("utf-8"))
        change(spec)
        path.write_text(json.dumps(spec, ensure_ascii=False), "utf-8")

    def options(self, quiz=None):
        question = (quiz or self.quiz).questions.order_by("order").first()
        return [
            (o.text, {w.outcome.slug: w.weight for w in o.weights.all()})
            for o in question.options.order_by("order")
        ]

    def test_unchanged_content_keeps_the_version(self):
        version = self.quiz.version
        result = load_content(self.dir, sync_questions=True)
        self.assertEqual(result.quizzes_synced, [])
        self.assertEqual(len(result.quizzes_skipped), QUIZ_COUNT)
        self.quiz.refresh_from_db()
        self.assertEqual(self.quiz.version, version)

    def test_adds_edits_and_removes_options(self):
        def change(spec):
            options = spec["questions"][0]["options"]
            options[0] = ["Yepyeni metin", {"latte": 1, "espresso": 1}]
            options.pop()  # last option goes away
            options.append(["Eklenen şık", {"turk-kahvesi": 2}])
            spec["ai_mode"] = "off"

        version = self.quiz.version
        attempt_answers = self.options()
        self.edit(change)
        result = load_content(self.dir, sync_questions=True)
        self.assertEqual(result.quizzes_synced, ["hangi-kahve-tursun"])
        self.quiz.refresh_from_db()
        options = self.options()
        self.assertEqual(options[0], ("Yepyeni metin", {"latte": 1, "espresso": 1}))
        self.assertEqual(options[-1], ("Eklenen şık", {"turk-kahvesi": 2}))
        self.assertEqual(len(options), len(attempt_answers))
        self.assertEqual(self.quiz.ai_mode, "off")
        self.assertGreater(self.quiz.version, version)
        self.assertTrue(self.quiz.is_published)
        self.assertTrue(validate_quiz(self.quiz).is_valid)

    def test_range_points(self):
        self.edit(
            lambda spec: spec["questions"][0]["options"].append(["Yeni orta şık", 1]),
            slug="ne-kadar-meraklisin",
        )
        load_content(self.dir, sync_questions=True)
        quiz = Quiz.objects.get(slug="ne-kadar-meraklisin")
        option = quiz.questions.order_by("order").first().options.order_by("order").last()
        self.assertEqual((option.text, option.points), ("Yeni orta şık", 1))

    def test_question_count_must_match(self):
        self.edit(lambda spec: spec["questions"].pop())
        with self.assertRaisesMessage(ContentError, "question count differs"):
            load_content(self.dir, sync_questions=True)

    def test_invalid_result_rolls_back(self):
        def break_it(spec):
            for question in spec["questions"]:
                question["options"] = question["options"][:1]

        before = self.options()
        self.edit(break_it)
        with self.assertRaises(ContentError):
            load_content(self.dir, sync_questions=True)
        self.assertEqual(self.options(), before)

    def test_past_results_keep_their_snapshot(self):
        from django.test import Client
        from django.urls import reverse

        from apps.quizzes.models import QuizAttempt
        from apps.quizzes.tests.test_play import answer_data

        client = Client()
        client.post(reverse("quizzes:complete", args=[self.quiz.slug]), answer_data(self.quiz, 0))
        attempt = QuizAttempt.objects.get()
        first = attempt.answers[0]["option"]
        self.edit(
            lambda spec: spec["questions"][0]["options"].__setitem__(0, ["Değişti", {"latte": 2}])
        )
        load_content(self.dir, sync_questions=True)
        attempt.refresh_from_db()
        self.assertEqual(attempt.answers[0]["option"], first)
        response = client.get(reverse("quizzes:result", args=[attempt.public_id]))
        self.assertEqual(response.status_code, 200)

    def test_command_flag(self):
        self.edit(lambda spec: spec["questions"][0].__setitem__("text", "Yeni soru metni?"))
        out = StringIO()
        with mock.patch("apps.quizzes.management.commands.load_content.load_content") as load:
            load.return_value = load_content(self.dir, sync_questions=True)
            call_command("load_content", "--sync-questions", stdout=out)
        self.assertTrue(load.call_args.kwargs["sync_questions"])
        self.assertIn("synced: hangi-kahve-tursun", out.getvalue())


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
