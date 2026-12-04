from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError, transaction
from django.db.models.deletion import ProtectedError
from django.test import TestCase

from apps.catalog.models import Category, Quiz
from apps.quizzes.models import Option, OptionWeight, Outcome, Question, QuizAttempt, Trait

from .factories import make_category, make_match_quiz, make_quiz


class CatalogModelTests(TestCase):
    def test_turkish_slugs_are_unique(self):
        first = make_category(name="Işık Ölçüsü")
        second = make_category(name="IŞIK ölçüsü")
        self.assertEqual(first.slug, "isik-olcusu")
        self.assertEqual(second.slug, "isik-olcusu-2")

    def test_slug_kept_on_resave(self):
        quiz = make_quiz(title="Gerçek Kişiliğin")
        quiz.title = "Başka"
        quiz.save()
        self.assertEqual(quiz.slug, "gercek-kisiligin")

    def test_search_text_normalized(self):
        quiz = make_quiz(title="İçindeki Çocuk", short_description="Şaşırtıcı")
        self.assertIn("icindeki cocuk", quiz.search_text)
        self.assertIn("sasirtici", quiz.search_text)
        quiz.title = "Güneş"
        quiz.save(update_fields=["title"])
        quiz.refresh_from_db()
        self.assertTrue(quiz.search_text.startswith("gunes"))

    def test_cover_alt_required_with_image(self):
        quiz = make_quiz()
        quiz.cover_image = SimpleUploadedFile("a.png", b"x")
        with self.assertRaises(ValidationError) as ctx:
            quiz.clean()
        self.assertIn("cover_alt", ctx.exception.message_dict)

    def test_category_protected(self):
        quiz = make_quiz()
        with self.assertRaises(ProtectedError):
            Category.objects.filter(pk=quiz.category_id).delete()


class QuizContentModelTests(TestCase):
    def setUp(self):
        self.quiz = make_match_quiz()

    def test_question_order_unique(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Question.objects.create(quiz=self.quiz, text="x", order=1)

    def test_option_order_unique(self):
        question = self.quiz.questions.first()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Option.objects.create(question=question, text="x", order=1)

    def test_weight_needs_exactly_one_target(self):
        option = Option.objects.filter(question__quiz=self.quiz).first()
        outcome = self.quiz.outcomes.first()
        trait = Trait.objects.create(quiz=self.quiz, key="k", name="K")
        with self.assertRaises(IntegrityError), transaction.atomic():
            OptionWeight.objects.create(option=option, weight=1)
        with self.assertRaises(IntegrityError), transaction.atomic():
            OptionWeight.objects.create(option=option, outcome=outcome, trait=trait, weight=1)

    def test_weight_unique_per_target(self):
        weight = OptionWeight.objects.filter(option__question__quiz=self.quiz).first()
        with self.assertRaises(IntegrityError), transaction.atomic():
            OptionWeight.objects.create(option=weight.option, outcome=weight.outcome, weight=5)

    def test_weight_clean_rejects_other_quiz(self):
        other = make_match_quiz(title="Başka test")
        option = Option.objects.filter(question__quiz=self.quiz).first()
        weight = OptionWeight(option=option, outcome=other.outcomes.first(), weight=1)
        with self.assertRaises(ValidationError):
            weight.clean()
        with self.assertRaises(ValidationError):
            OptionWeight(option=option, weight=1).clean()
        OptionWeight(option=option, outcome=self.quiz.outcomes.last(), weight=1).clean()

    def test_outcome_slug_unique_per_quiz(self):
        other = make_match_quiz(title="Başka test")
        a = self.quiz.outcomes.get(title="Baykuş")
        b = other.outcomes.get(title="Baykuş")
        self.assertEqual(a.slug, b.slug)
        again = Outcome.objects.create(quiz=self.quiz, title="Baykuş", short_description="x")
        self.assertEqual(again.slug, "baykus-2")

    def test_outcome_clean(self):
        outcome = Outcome(quiz=self.quiz, title="x", short_description="x")
        outcome.full_clean()
        bad_cases = [
            {"min_score": 5, "max_score": 1},
            {"strengths": "metin"},
            {"suggestions": [1, 2]},
            {"target_profile": {"a": 101}},
            {"target_profile": {"a": True}},
            {"target_profile": ["a"]},
        ]
        for case in bad_cases:
            with self.subTest(case=case):
                candidate = Outcome(quiz=self.quiz, title="x", short_description="x", **case)
                with self.assertRaises(ValidationError):
                    candidate.clean()

    def test_image_alt_required(self):
        question = Question(
            quiz=self.quiz, text="x", order=9, image=SimpleUploadedFile("a.png", b"x")
        )
        with self.assertRaises(ValidationError):
            question.clean()
        option = Option(question=question, text="x", image=SimpleUploadedFile("a.png", b"x"))
        with self.assertRaises(ValidationError):
            option.clean()

    def test_question_count_follows_questions(self):
        self.quiz.refresh_from_db()
        self.assertEqual(self.quiz.question_count, 2)
        self.quiz.questions.first().delete()
        self.quiz.refresh_from_db()
        self.assertEqual(self.quiz.question_count, 1)

    def test_quiz_delete_cascades(self):
        quiz_id = self.quiz.pk
        self.quiz.delete()
        self.assertFalse(Question.objects.filter(quiz_id=quiz_id).exists())

    def test_attempt_protects_quiz(self):
        QuizAttempt.objects.create(quiz=self.quiz, quiz_version=1, answers_hash="0" * 64)
        with self.assertRaises(ProtectedError):
            self.quiz.delete()

    def test_str(self):
        weight = OptionWeight.objects.filter(option__question__quiz=self.quiz).first()
        self.assertIn("→", str(weight))
        attempt = QuizAttempt.objects.create(quiz=self.quiz, quiz_version=1, answers_hash="0" * 64)
        self.assertEqual(str(attempt), str(attempt.public_id))
        self.assertEqual(str(self.quiz.outcomes.first()), "Baykuş")


class VersionBumpTests(TestCase):
    def setUp(self):
        self.quiz = make_match_quiz()

    def version(self):
        return Quiz.objects.get(pk=self.quiz.pk).version

    def test_draft_changes_keep_version(self):
        Question.objects.create(quiz=self.quiz, text="yeni", order=9)
        self.assertEqual(self.version(), 1)

    def test_published_changes_bump_version(self):
        Quiz.objects.filter(pk=self.quiz.pk).update(status=Quiz.Status.PUBLISHED)
        question = self.quiz.questions.first()
        option = question.options.first()
        changes = [
            lambda: Question.objects.create(quiz=self.quiz, text="yeni", order=9),
            lambda: option.save(),
            lambda: option.weights.first().save(),
            lambda: self.quiz.outcomes.first().save(),
            lambda: Trait.objects.create(quiz=self.quiz, key="k", name="K"),
            lambda: option.delete(),
        ]
        expected = 1
        for change in changes:
            before = self.version()
            change()
            self.assertGreater(self.version(), before)
            expected = self.version()
        self.assertGreater(expected, 1)
