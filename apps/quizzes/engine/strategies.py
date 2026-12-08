"""The three scoring strategies (docs/ARCHITECTURE.md §5.2)."""

from django.utils.translation import gettext as _

from .base import (
    BaseStrategy,
    OptionData,
    QuizSnapshot,
    ScoreResult,
    ScoringError,
    round_half_up,
    tie_break_key,
)

# Above this many distinct reachable totals, range coverage is checked by interval only.
MAX_REACHABLE_TOTALS = 100_000
TOP_MATCHES = 3


def reachable_totals(snapshot: QuizSnapshot) -> set[int] | None:
    """Every total score a respondent can reach (None if the set grows too large)."""
    totals = {0}
    for question in snapshot.questions:
        points = {option.points for option in question.options}
        totals = {total + p for total in totals for p in points}
        if len(totals) > MAX_REACHABLE_TOTALS:
            return None
    return totals


class RangeStrategy(BaseStrategy):
    """Sum of option points → the outcome whose [min_score, max_score] holds the total."""

    key = "range"

    def score(self, snapshot, options):
        total = sum(option.points for option in options)
        matches = [
            outcome
            for outcome in snapshot.outcomes
            if outcome.min_score is not None
            and outcome.max_score is not None
            and outcome.min_score <= total <= outcome.max_score
        ]
        if not matches:
            raise ScoringError(f"no outcome covers total {total}")
        winner = min(matches, key=tie_break_key)
        return ScoreResult(outcome_id=winner.id, total_points=total)

    def validate(self, snapshot):
        errors, warnings = [], []
        ranged = []
        for outcome in snapshot.outcomes:
            if outcome.min_score is None or outcome.max_score is None:
                errors.append(
                    _("“%(title)s” sonucunun puan aralığı (en düşük/en yüksek) eksik.")
                    % {"title": outcome.title}
                )
            elif outcome.min_score > outcome.max_score:
                errors.append(
                    _("“%(title)s” sonucunda en düşük puan en yüksekten büyük.")
                    % {"title": outcome.title}
                )
            else:
                ranged.append(outcome)

        ranged.sort(key=lambda o: (o.min_score, o.max_score))
        for left, right in zip(ranged, ranged[1:], strict=False):
            if right.min_score <= left.max_score:
                errors.append(
                    _("“%(a)s” ve “%(b)s” sonuçlarının puan aralıkları çakışıyor.")
                    % {"a": left.title, "b": right.title}
                )
        if errors or not snapshot.questions:
            return errors, warnings

        totals = reachable_totals(snapshot)
        if totals is None:
            low = sum(min(o.points for o in q.options) for q in snapshot.questions)
            high = sum(max(o.points for o in q.options) for q in snapshot.questions)
            totals = set(range(low, high + 1))

        uncovered = sorted(
            t for t in totals if not any(o.min_score <= t <= o.max_score for o in ranged)
        )
        if uncovered:
            shown = ", ".join(str(t) for t in uncovered[:10])
            errors.append(
                _("Şu toplam puanlar hiçbir sonuca düşmüyor: %(totals)s") % {"totals": shown}
            )
        for outcome in ranged:
            if not any(outcome.min_score <= t <= outcome.max_score for t in totals):
                warnings.append(
                    _("“%(title)s” sonucuna hiçbir cevap kombinasyonuyla ulaşılamıyor.")
                    % {"title": outcome.title}
                )
        return errors, warnings


def _max_possible(snapshot: QuizSnapshot, weights_of) -> int:
    """Highest reachable sum for one target, choosing the best option per question."""
    return sum(
        max(max((weights_of(o) for o in q.options), default=0), 0) for q in snapshot.questions
    )


class OutcomeMatchStrategy(BaseStrategy):
    """Options add weight to outcomes; highest total wins, ties by tie_break_order."""

    key = "outcome_match"

    def score(self, snapshot, options):
        scores = {outcome.id: 0 for outcome in snapshot.outcomes}
        for option in options:
            for outcome_id, weight in option.outcome_weights.items():
                if outcome_id in scores:
                    scores[outcome_id] += weight
        if not scores:
            raise ScoringError("quiz has no outcomes")

        ranked = sorted(snapshot.outcomes, key=lambda o: (-scores[o.id], *tie_break_key(o)))
        # One shared denominator (the winner's highest reachable score) keeps the shown
        # percentages in the same order as the ranking; per-outcome maxima could invert it.
        winner_id = ranked[0].id
        best = _max_possible(snapshot, lambda o: o.outcome_weights.get(winner_id, 0))
        matches = []
        for outcome in ranked[:TOP_MATCHES]:
            percent = round_half_up(100 * scores[outcome.id] / best) if best > 0 else 0
            matches.append({"outcome_id": outcome.id, "percent": max(0, min(100, percent))})
        return ScoreResult(
            outcome_id=ranked[0].id, outcome_scores=scores, match_percentages=matches
        )

    def validate(self, snapshot):
        errors, warnings = [], []
        if len(snapshot.outcomes) < 2:
            errors.append(_("Kategori eşleştirmede en az 2 sonuç tipi olmalıdır."))
        for outcome in snapshot.outcomes:
            best = _max_possible(snapshot, lambda o, oid=outcome.id: o.outcome_weights.get(oid, 0))
            if best <= 0:
                errors.append(
                    _("“%(title)s” sonucuna hiçbir seçenek pozitif ağırlık vermiyor.")
                    % {"title": outcome.title}
                )
        for question in snapshot.questions:
            if not any(option.outcome_weights for option in question.options):
                warnings.append(
                    _("Soru #%(id)s hiçbir sonuca ağırlık vermiyor (puanlamayı etkilemez).")
                    % {"id": question.id}
                )
        if any(option.trait_weights for q in snapshot.questions for option in q.options):
            errors.append(_("Bu stratejide ağırlıklar özelliklere değil sonuç tiplerine verilir."))
        return errors, warnings


def _trait_bounds(snapshot: QuizSnapshot, key: str) -> tuple[int, int]:
    low = high = 0
    for question in snapshot.questions:
        values = [option.trait_weights.get(key, 0) for option in question.options]
        low += min(values, default=0)
        high += max(values, default=0)
    return low, high


class TraitProfileStrategy(BaseStrategy):
    """Options weight traits → 0–100 profile; nearest outcome target profile (Manhattan)."""

    key = "trait_profile"

    def profile(self, snapshot: QuizSnapshot, options: list[OptionData]) -> dict[str, int]:
        result = {}
        for key in snapshot.trait_keys:
            raw = sum(option.trait_weights.get(key, 0) for option in options)
            low, high = _trait_bounds(snapshot, key)
            result[key] = round_half_up(100 * (raw - low) / (high - low)) if high > low else 50
        return result

    def score(self, snapshot, options):
        if not snapshot.outcomes or not snapshot.trait_keys:
            raise ScoringError("quiz has no outcomes or traits")
        profile = self.profile(snapshot, options)
        span = 100 * len(snapshot.trait_keys)

        def distance(outcome):
            return sum(
                abs(profile[key] - outcome.target_profile.get(key, 50))
                for key in snapshot.trait_keys
            )

        ranked = sorted(snapshot.outcomes, key=lambda o: (distance(o), *tie_break_key(o)))
        matches = [
            {"outcome_id": o.id, "percent": round_half_up(100 * (1 - distance(o) / span))}
            for o in ranked[:TOP_MATCHES]
        ]
        return ScoreResult(outcome_id=ranked[0].id, trait_scores=profile, match_percentages=matches)

    def validate(self, snapshot):
        errors, warnings = [], []
        keys = set(snapshot.trait_keys)
        if not keys:
            errors.append(_("Özellik profili stratejisinde en az 1 özellik olmalıdır."))
        if len(snapshot.outcomes) < 2:
            errors.append(_("Özellik profili stratejisinde en az 2 sonuç tipi olmalıdır."))
        for key in snapshot.trait_keys:
            low, high = _trait_bounds(snapshot, key)
            if high <= low:
                errors.append(
                    _("“%(key)s” özelliği hiçbir cevapla değişmiyor; ağırlık ekleyin.")
                    % {"key": key}
                )
        for outcome in snapshot.outcomes:
            if set(outcome.target_profile) != keys:
                errors.append(
                    _("“%(title)s” sonucunun hedef profili tüm özellikleri içermeli.")
                    % {"title": outcome.title}
                )
        if any(option.outcome_weights for q in snapshot.questions for option in q.options):
            errors.append(_("Bu stratejide ağırlıklar sonuç tiplerine değil özelliklere verilir."))
        return errors, warnings
