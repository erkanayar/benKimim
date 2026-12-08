"""Budget and abuse limits for new AI generations (docs/AI_INTEGRATION.md §6.3).

Cache hits never count. A generation reserves its slot before the OpenAI call, so
parallel requests cannot overshoot the daily limits; the estimated cost is added to the
monthly counter afterwards. A failed call gives the person's slot back.
"""

import hashlib
from decimal import Decimal

from django.conf import settings
from django.db import transaction
from django.db.models import F
from django.utils import timezone

from .models import AIQuotaCounter


def _session_tag(session_key: str | None) -> str:
    # The raw session id is never stored outside the session table.
    return hashlib.sha256((session_key or "none").encode()).hexdigest()[:32]


def scopes(client_key: str, session_key: str | None, user_id: int | None = None) -> dict[str, str]:
    today = timezone.localdate()
    day = today.isoformat()
    names = {
        "global_day": f"global:day:{day}",
        "global_month": f"global:month:{today:%Y-%m}",
    }
    # Members have one personal daily limit; guests are limited per client and session.
    if user_id is not None:
        names["user_day"] = f"user:{user_id}:day:{day}"
    else:
        names["client_day"] = f"client:{client_key}:day:{day}"
        names["session_day"] = f"session:{_session_tag(session_key)}:day:{day}"
    return names


PERSONAL_LIMITS = {
    "user_day": "AI_USER_DAILY_LIMIT",
    "client_day": "AI_CLIENT_DAILY_LIMIT",
    "session_day": "AI_SESSION_DAILY_LIMIT",
}


def exceeded(client_key: str, session_key: str | None, user_id: int | None = None) -> str | None:
    """Name of the first limit that is used up, or None (read only)."""
    names = scopes(client_key, session_key, user_id)
    rows = {row.scope: row for row in AIQuotaCounter.objects.filter(scope__in=names.values())}
    return _first_exceeded(names, rows)


def _first_exceeded(names: dict[str, str], rows: dict[str, AIQuotaCounter]) -> str | None:
    def count(name):
        row = rows.get(names[name])
        return row.count if row else 0

    month = rows.get(names["global_month"])
    if month and month.cost_usd >= Decimal(str(settings.AI_MONTHLY_BUDGET_USD)):
        return "global_month"
    limits = {"global_day": settings.AI_DAILY_REQUEST_LIMIT}
    for name, setting in PERSONAL_LIMITS.items():
        if name in names:
            limits[name] = getattr(settings, setting)
    for name, limit in limits.items():
        if count(name) >= limit:
            return name
    return None


def _bump(scope: str, count: int = 0, cost: Decimal = Decimal(0)) -> None:
    AIQuotaCounter.objects.get_or_create(scope=scope)
    AIQuotaCounter.objects.filter(scope=scope).update(
        count=F("count") + count, cost_usd=F("cost_usd") + cost
    )


def reserve(client_key: str, session_key: str | None, user_id: int | None = None) -> str | None:
    """Take one slot in every scope, or none: the name of the used-up limit, else None.

    Check and increment happen under row locks in one transaction, so parallel requests
    cannot all pass the check and overshoot the daily limits or the monthly budget.
    """
    names = scopes(client_key, session_key, user_id)
    with transaction.atomic():
        for scope in names.values():
            AIQuotaCounter.objects.get_or_create(scope=scope)
        locked = AIQuotaCounter.objects.select_for_update().filter(scope__in=names.values())
        rows = {row.scope: row for row in locked.order_by("scope")}  # fixed lock order
        limit = _first_exceeded(names, rows)
        if limit is None:
            AIQuotaCounter.objects.filter(scope__in=names.values()).update(count=F("count") + 1)
    return limit


def release(client_key: str, session_key: str | None, user_id: int | None = None) -> None:
    """Give back the person's daily slot after a failed call (not their fault).

    The global day count and the cost stay, so an outage cannot burn the budget unseen.
    """
    names = scopes(client_key, session_key, user_id)
    personal = [scope for name, scope in names.items() if name in PERSONAL_LIMITS]
    AIQuotaCounter.objects.filter(scope__in=personal, count__gt=0).update(count=F("count") - 1)


def add_cost(cost: Decimal) -> None:
    if cost:
        _bump(f"global:month:{timezone.localdate():%Y-%m}", cost=cost)


def estimate_cost(input_tokens: int, output_tokens: int) -> Decimal:
    price_in = Decimal(str(settings.AI_PRICE_INPUT_PER_MTOK))
    price_out = Decimal(str(settings.AI_PRICE_OUTPUT_PER_MTOK))
    cost = (input_tokens * price_in + output_tokens * price_out) / Decimal(1_000_000)
    return cost.quantize(Decimal("0.000001"))
