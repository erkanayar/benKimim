"""Small builders for quiz content in tests."""

from apps.catalog.models import Category, Quiz
from apps.quizzes.models import Option, OptionWeight, Outcome, Question, Trait


def make_category(**kwargs):
    defaults = {"name": "Kişilik"}
    return Category.objects.create(**(defaults | kwargs))


def make_quiz(category=None, **kwargs):
    defaults = {
        "title": "Hangi hayvansın?",
        "short_description": "Kısa açıklama",
        "description": "Uzun açıklama",
        "scoring_strategy": Quiz.ScoringStrategy.OUTCOME_MATCH,
    }
    return Quiz.objects.create(category=category or make_category(), **(defaults | kwargs))


def make_match_quiz(**kwargs):
    """Valid outcome_match quiz: 2 questions × 2 options, 2 outcomes."""
    quiz = make_quiz(**kwargs)
    a = Outcome.objects.create(
        quiz=quiz, title="Baykuş", short_description="Sakin", tie_break_order=0
    )
    b = Outcome.objects.create(
        quiz=quiz, title="Tilki", short_description="Meraklı", tie_break_order=1
    )
    for q_order in (1, 2):
        question = Question.objects.create(quiz=quiz, text=f"Soru {q_order}", order=q_order)
        for o_order, outcome in ((1, a), (2, b)):
            option = Option.objects.create(
                question=question, text=f"Seçenek {o_order}", order=o_order
            )
            OptionWeight.objects.create(option=option, outcome=outcome, weight=1)
    return quiz


def make_range_quiz(**kwargs):
    quiz = make_quiz(scoring_strategy=Quiz.ScoringStrategy.RANGE, **kwargs)
    question = Question.objects.create(quiz=quiz, text="Soru", order=1)
    Option.objects.create(question=question, text="Az", order=1, points=0)
    Option.objects.create(question=question, text="Çok", order=2, points=1)
    Outcome.objects.create(
        quiz=quiz, title="Düşük", short_description="d", min_score=0, max_score=0
    )
    Outcome.objects.create(
        quiz=quiz, title="Yüksek", short_description="y", min_score=1, max_score=1
    )
    return quiz


def make_trait_quiz(**kwargs):
    quiz = make_quiz(scoring_strategy=Quiz.ScoringStrategy.TRAIT_PROFILE, **kwargs)
    trait = Trait.objects.create(quiz=quiz, key="sosyal", name="Sosyallik")
    question = Question.objects.create(quiz=quiz, text="Soru", order=1)
    yes = Option.objects.create(question=question, text="Evet", order=1)
    Option.objects.create(question=question, text="Hayır", order=2)
    OptionWeight.objects.create(option=yes, trait=trait, weight=2)
    Outcome.objects.create(
        quiz=quiz, title="Sosyal", short_description="s", target_profile={"sosyal": 100}
    )
    Outcome.objects.create(
        quiz=quiz, title="Sakin", short_description="k", target_profile={"sosyal": 0}
    )
    return quiz
