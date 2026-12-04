"""Strategy registry: ``Quiz.scoring_strategy`` value → strategy instance."""

from .base import BaseStrategy
from .strategies import OutcomeMatchStrategy, RangeStrategy, TraitProfileStrategy

_REGISTRY: dict[str, BaseStrategy] = {}


def register(strategy: BaseStrategy) -> BaseStrategy:
    _REGISTRY[strategy.key] = strategy
    return strategy


def get_strategy(key: str) -> BaseStrategy:
    try:
        return _REGISTRY[key]
    except KeyError as exc:
        raise KeyError(f"unknown scoring strategy: {key!r}") from exc


def strategy_keys() -> set[str]:
    return set(_REGISTRY)


for _strategy in (RangeStrategy(), OutcomeMatchStrategy(), TraitProfileStrategy()):
    register(_strategy)
