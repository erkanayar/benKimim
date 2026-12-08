from unittest import mock

from django.test import SimpleTestCase

from apps.catalog.models import Quiz
from apps.quizzes import engine
from apps.quizzes.engine import (
    InvalidAnswers,
    OptionData,
    OutcomeData,
    QuestionData,
    QuizSnapshot,
    ScoringError,
)
from apps.quizzes.engine.base import round_half_up
from apps.quizzes.engine.strategies import RangeStrategy, reachable_totals


def q(qid, *options):
    return QuestionData(id=qid, options=tuple(options))


def range_snapshot(outcomes=None):
    # Two questions, points 0/1/2 each → totals 0..4
    questions = (
        q(1, OptionData(11, points=0), OptionData(12, points=1), OptionData(13, points=2)),
        q(2, OptionData(21, points=0), OptionData(22, points=1), OptionData(23, points=2)),
    )
    outcomes = outcomes or (
        OutcomeData(100, "Düşük", 0, 0, 1),
        OutcomeData(101, "Orta", 1, 2, 2),
        OutcomeData(102, "Yüksek", 2, 3, 4),
    )
    return QuizSnapshot("range", questions, tuple(outcomes))


def match_snapshot(outcomes=None):
    questions = (
        q(1, OptionData(11, outcome_weights={100: 2}), OptionData(12, outcome_weights={101: 2})),
        q(
            2,
            OptionData(21, outcome_weights={100: 1, 101: 1}),
            OptionData(22, outcome_weights={102: 3}),
        ),
    )
    outcomes = outcomes or (
        OutcomeData(100, "A", tie_break_order=1),
        OutcomeData(101, "B", tie_break_order=0),
        OutcomeData(102, "C", tie_break_order=2),
    )
    return QuizSnapshot("outcome_match", questions, tuple(outcomes))


def trait_snapshot(outcomes=None):
    questions = (
        q(1, OptionData(11, trait_weights={"s": 2}), OptionData(12, trait_weights={"p": 2})),
        q(
            2,
            OptionData(21, trait_weights={"s": 2}),
            OptionData(22, trait_weights={"p": 2, "s": -2}),
        ),
    )
    outcomes = outcomes or (
        OutcomeData(100, "Sosyal", 0, target_profile={"s": 100, "p": 0}),
        OutcomeData(101, "Planlı", 1, target_profile={"s": 0, "p": 100}),
        OutcomeData(102, "Dengeli", 2, target_profile={"s": 50, "p": 50}),
    )
    return QuizSnapshot("trait_profile", questions, tuple(outcomes), trait_keys=("s", "p"))


class AnswerValidationTests(SimpleTestCase):
    def test_missing_question(self):
        with self.assertRaises(InvalidAnswers):
            engine.score(range_snapshot(), {1: 11})

    def test_unknown_question(self):
        with self.assertRaises(InvalidAnswers):
            engine.score(range_snapshot(), {1: 11, 2: 21, 3: 31})

    def test_option_from_other_question(self):
        with self.assertRaises(InvalidAnswers):
            engine.score(range_snapshot(), {1: 21, 2: 21})

    def test_unknown_strategy(self):
        snapshot = QuizSnapshot("nope", (), ())
        with self.assertRaises(KeyError):
            engine.score(snapshot, {})


class RegistryTests(SimpleTestCase):
    def test_registry_matches_model_choices(self):
        self.assertEqual(engine.strategy_keys(), set(Quiz.ScoringStrategy.values))

    def test_register_new_strategy(self):
        class Fixed(engine.get_strategy("range").__class__):
            key = "fixed_test"

        engine.register(Fixed())
        self.assertIsInstance(engine.get_strategy("fixed_test"), Fixed)
        from apps.quizzes.engine.registry import _REGISTRY

        _REGISTRY.pop("fixed_test")


class RangeStrategyTests(SimpleTestCase):
    def test_boundaries(self):
        cases = {
            (11, 21): 100,
            (12, 21): 100,
            (12, 22): 101,
            (13, 21): 101,
            (13, 22): 102,
            (13, 23): 102,
        }
        for (a, b), expected in cases.items():
            with self.subTest(a=a, b=b):
                result = engine.score(range_snapshot(), {1: a, 2: b})
                self.assertEqual(result.outcome_id, expected)
                self.assertIsNotNone(result.total_points)

    def test_total_points_reported(self):
        self.assertEqual(engine.score(range_snapshot(), {1: 13, 2: 22}).total_points, 3)

    def test_gap_raises(self):
        snapshot = range_snapshot((OutcomeData(100, "A", 0, 0, 1), OutcomeData(101, "B", 1, 3, 4)))
        with self.assertRaises(ScoringError):
            engine.score(snapshot, {1: 13, 2: 21})

    def test_overlap_uses_tie_break(self):
        snapshot = range_snapshot((OutcomeData(100, "A", 5, 0, 4), OutcomeData(101, "B", 1, 0, 4)))
        self.assertEqual(engine.score(snapshot, {1: 11, 2: 21}).outcome_id, 101)

    def test_validate_ok(self):
        self.assertEqual(RangeStrategy().validate(range_snapshot()), ([], []))

    def test_validate_missing_range(self):
        snapshot = range_snapshot(
            (OutcomeData(100, "A", 0, None, 4), OutcomeData(101, "B", 1, 0, 4))
        )
        errors, _ = RangeStrategy().validate(snapshot)
        self.assertTrue(any("eksik" in e for e in errors))

    def test_validate_inverted_range(self):
        snapshot = range_snapshot((OutcomeData(100, "A", 0, 4, 0),))
        errors, _ = RangeStrategy().validate(snapshot)
        self.assertTrue(errors)

    def test_validate_overlap(self):
        snapshot = range_snapshot((OutcomeData(100, "A", 0, 0, 2), OutcomeData(101, "B", 1, 2, 4)))
        errors, _ = RangeStrategy().validate(snapshot)
        self.assertTrue(any("çakışıyor" in e for e in errors))

    def test_validate_gap(self):
        snapshot = range_snapshot((OutcomeData(100, "A", 0, 0, 1), OutcomeData(101, "B", 1, 3, 4)))
        errors, _ = RangeStrategy().validate(snapshot)
        self.assertTrue(any("2" in e and "düşmüyor" in e for e in errors))

    def test_validate_unreachable_outcome_is_warning(self):
        snapshot = range_snapshot(
            (OutcomeData(100, "A", 0, 0, 4), OutcomeData(101, "Asla", 1, 10, 20))
        )
        errors, warnings = RangeStrategy().validate(snapshot)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)

    def test_gap_only_on_unreachable_totals_is_fine(self):
        # Points 0 or 10 → totals {0, 10, 20}; ranges need not cover 1..9.
        questions = tuple(
            q(i, OptionData(i * 10, points=0), OptionData(i * 10 + 1, points=10)) for i in (1, 2)
        )
        outcomes = (
            OutcomeData(1, "A", 0, 0, 0),
            OutcomeData(2, "B", 1, 10, 10),
            OutcomeData(3, "C", 2, 20, 20),
        )
        errors, _ = RangeStrategy().validate(QuizSnapshot("range", questions, outcomes))
        self.assertEqual(errors, [])

    @mock.patch("apps.quizzes.engine.strategies.MAX_REACHABLE_TOTALS", 20)
    def test_large_total_space_falls_back_to_interval(self):
        questions = tuple(
            q(i, *(OptionData(i * 100 + p, points=p * 10 ** (i - 1)) for p in range(5)))
            for i in (1, 2, 3)
        )  # 125 distinct totals > patched limit
        self.assertIsNone(reachable_totals(QuizSnapshot("range", questions, ())))
        outcomes = (OutcomeData(1, "Hepsi", 0, 0, 444),)
        errors, _ = RangeStrategy().validate(QuizSnapshot("range", questions, outcomes))
        self.assertEqual(errors, [])
        partial = (OutcomeData(1, "Yarım", 0, 0, 400),)
        errors, _ = RangeStrategy().validate(QuizSnapshot("range", questions, partial))
        self.assertTrue(errors)


class OutcomeMatchStrategyTests(SimpleTestCase):
    def test_highest_score_wins(self):
        result = engine.score(match_snapshot(), {1: 11, 2: 21})
        self.assertEqual(result.outcome_id, 100)
        self.assertEqual(result.outcome_scores, {100: 3, 101: 1, 102: 0})

    def test_tie_break_order(self):
        # 101: 2+1 = 3, 100: 0+1... use 12 + 21 → 100:1, 101:3. Build an explicit tie instead.
        snapshot = match_snapshot()
        result = engine.score(snapshot, {1: 12, 2: 22})  # 101: 2, 102: 3 → 102 wins
        self.assertEqual(result.outcome_id, 102)
        tie = QuizSnapshot(
            "outcome_match",
            (q(1, OptionData(1, outcome_weights={100: 1, 101: 1}), OptionData(2)),),
            (OutcomeData(100, "A", 1), OutcomeData(101, "B", 0)),
        )
        self.assertEqual(engine.score(tie, {1: 1}).outcome_id, 101)

    def test_tie_break_falls_back_to_id(self):
        tie = QuizSnapshot(
            "outcome_match",
            (q(1, OptionData(1, outcome_weights={7: 1, 5: 1}), OptionData(2)),),
            (OutcomeData(7, "A", 0), OutcomeData(5, "B", 0)),
        )
        self.assertEqual(engine.score(tie, {1: 1}).outcome_id, 5)

    def test_match_percentages(self):
        result = engine.score(match_snapshot(), {1: 11, 2: 21})
        # Max possible: 100 → 2+1=3, 101 → 2+1=3, 102 → 0+3=3
        self.assertEqual(
            result.match_percentages,
            [
                {"outcome_id": 100, "percent": 100},
                {"outcome_id": 101, "percent": 33},
                {"outcome_id": 102, "percent": 0},
            ],
        )

    def test_percentages_follow_ranking(self):
        # A: 2 of a possible 4, B: 1 of a possible 1. Per-outcome maxima would show
        # A 50% under B 100%; the shared denominator shows A 50%, B 25%.
        snapshot = QuizSnapshot(
            "outcome_match",
            (
                q(
                    1,
                    OptionData(11, outcome_weights={1: 2}),
                    OptionData(12, outcome_weights={1: 4}),
                ),
                q(2, OptionData(21, outcome_weights={2: 1}), OptionData(22)),
            ),
            (OutcomeData(1, "A", 0), OutcomeData(2, "B", 1)),
        )
        result = engine.score(snapshot, {1: 11, 2: 21})
        self.assertEqual(result.outcome_id, 1)
        self.assertEqual(
            result.match_percentages,
            [{"outcome_id": 1, "percent": 50}, {"outcome_id": 2, "percent": 25}],
        )

    def test_percentages_clamped_and_top_three(self):
        outcomes = tuple(OutcomeData(i, str(i), i) for i in range(1, 6))
        snapshot = QuizSnapshot(
            "outcome_match",
            (
                q(
                    1,
                    OptionData(1, outcome_weights={1: 2, 2: -5}),
                    OptionData(2, outcome_weights={2: 1}),
                ),
            ),
            outcomes,
        )
        result = engine.score(snapshot, {1: 1})
        self.assertEqual(len(result.match_percentages), 3)
        self.assertTrue(all(0 <= m["percent"] <= 100 for m in result.match_percentages))

    def test_weights_to_unknown_outcomes_are_ignored(self):
        snapshot = QuizSnapshot(
            "outcome_match",
            (q(1, OptionData(1, outcome_weights={999: 5, 1: 1}), OptionData(2)),),
            (OutcomeData(1, "A"),),
        )
        self.assertEqual(engine.score(snapshot, {1: 1}).outcome_scores, {1: 1})

    def test_no_outcomes_raises(self):
        snapshot = QuizSnapshot("outcome_match", (q(1, OptionData(1), OptionData(2)),), ())
        with self.assertRaises(ScoringError):
            engine.score(snapshot, {1: 1})

    def test_validate(self):
        strategy = engine.get_strategy("outcome_match")
        self.assertEqual(strategy.validate(match_snapshot()), ([], []))

        lonely = QuizSnapshot("outcome_match", match_snapshot().questions, (OutcomeData(100, "A"),))
        errors, _ = strategy.validate(lonely)
        self.assertTrue(any("en az 2" in e for e in errors))

        unreachable = match_snapshot(
            (
                OutcomeData(100, "A"),
                OutcomeData(101, "B"),
                OutcomeData(102, "C"),
                OutcomeData(103, "Boş"),
            )
        )
        errors, _ = strategy.validate(unreachable)
        self.assertTrue(any("Boş" in e for e in errors))

        mixed = QuizSnapshot(
            "outcome_match",
            (
                q(1, OptionData(1, outcome_weights={1: 1}), OptionData(2, outcome_weights={2: 1})),
                q(2, OptionData(3), OptionData(4, trait_weights={"x": 1})),
            ),
            (OutcomeData(1, "A"), OutcomeData(2, "B")),
        )
        errors, warnings = strategy.validate(mixed)
        self.assertTrue(any("özellik" in e for e in errors))
        self.assertEqual(len(warnings), 1)  # question 2 has no outcome weights


class TraitProfileStrategyTests(SimpleTestCase):
    def test_profile_normalization(self):
        result = engine.score(trait_snapshot(), {1: 11, 2: 21})
        # s: raw 4, range [-2, 4] → 100; p: raw 0, range [0, 4] → 0
        self.assertEqual(result.trait_scores, {"s": 100, "p": 0})
        self.assertEqual(result.outcome_id, 100)

    def test_nearest_outcome(self):
        self.assertEqual(engine.score(trait_snapshot(), {1: 12, 2: 22}).outcome_id, 101)
        # s: 2 → (2+2)/6 = 67, p: 2 → 50 → nearest "Dengeli"
        result = engine.score(trait_snapshot(), {1: 11, 2: 22})
        self.assertEqual(result.trait_scores, {"s": 33, "p": 50})
        self.assertEqual(result.outcome_id, 102)

    def test_match_percentages(self):
        result = engine.score(trait_snapshot(), {1: 11, 2: 21})
        self.assertEqual(result.match_percentages[0], {"outcome_id": 100, "percent": 100})
        self.assertEqual(len(result.match_percentages), 3)

    def test_tie_break(self):
        outcomes = (
            OutcomeData(100, "A", 1, target_profile={"s": 100, "p": 100}),
            OutcomeData(101, "B", 0, target_profile={"s": 100, "p": 100}),
        )
        self.assertEqual(engine.score(trait_snapshot(outcomes), {1: 11, 2: 21}).outcome_id, 101)

    def test_flat_trait_defaults_to_middle(self):
        snapshot = QuizSnapshot(
            "trait_profile",
            (q(1, OptionData(1), OptionData(2)),),
            (OutcomeData(1, "A", target_profile={"x": 50}),),
            trait_keys=("x",),
        )
        self.assertEqual(engine.score(snapshot, {1: 1}).trait_scores, {"x": 50})

    def test_no_traits_raises(self):
        snapshot = QuizSnapshot(
            "trait_profile", (q(1, OptionData(1), OptionData(2)),), (OutcomeData(1, "A"),)
        )
        with self.assertRaises(ScoringError):
            engine.score(snapshot, {1: 1})

    def test_validate(self):
        strategy = engine.get_strategy("trait_profile")
        self.assertEqual(strategy.validate(trait_snapshot()), ([], []))

        empty = QuizSnapshot("trait_profile", trait_snapshot().questions, (OutcomeData(1, "A"),))
        errors, _ = strategy.validate(empty)
        self.assertEqual(len(errors), 2)  # no traits, fewer than 2 outcomes
        flat = QuizSnapshot(
            "trait_profile",
            (q(1, OptionData(1, outcome_weights={1: 1}), OptionData(2)),),
            (OutcomeData(1, "A", target_profile={"x": 1}), OutcomeData(2, "B", target_profile={})),
            trait_keys=("x",),
        )
        errors, _ = strategy.validate(flat)
        self.assertTrue(any("değişmiyor" in e for e in errors))
        self.assertTrue(any("“B”" in e for e in errors))
        self.assertTrue(any("sonuç tiplerine" in e for e in errors))


class ResultTests(SimpleTestCase):
    def test_to_dict_is_json_safe(self):
        data = engine.score(match_snapshot(), {1: 11, 2: 21}).to_dict()
        self.assertEqual(data["outcome_scores"], {"100": 3, "101": 1, "102": 0})
        self.assertEqual(data["engine_version"], engine.ENGINE_VERSION)

    def test_round_half_up(self):
        self.assertEqual([round_half_up(v) for v in (0.5, 1.5, 2.5, -0.5, 33.3)], [1, 2, 3, -1, 33])
