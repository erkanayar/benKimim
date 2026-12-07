"""“Bu sonuç sana uydu mu?” (Faz 9).

One answer per result, which the owner may change. The answer lives on the attempt and is
deleted with it; each outcome keeps anonymous totals so we can see which outcome texts
do not land, even after guest results expire.
"""

from django.db import transaction
from django.db.models import F, Value
from django.db.models.functions import Greatest
from django.utils.translation import gettext as _

from .models import Outcome, QuizAttempt

CHOICES = {"1": True, "0": False}


def parse(value) -> bool | None:
    return CHOICES.get(value)


def _field(fits: bool) -> str:
    return "fit_yes" if fits else "fit_no"


def record(attempt: QuizAttempt, fits: bool) -> None:
    """Store the owner's answer and move the outcome's totals by the difference."""
    with transaction.atomic():
        row = QuizAttempt.objects.select_for_update().filter(pk=attempt.pk)
        previous = row.values_list("fit", flat=True).first()
        if previous is not fits:
            row.update(fit=fits)
            changes = {_field(fits): F(_field(fits)) + 1}
            if previous is not None:
                changes[_field(previous)] = Greatest(F(_field(previous)) - 1, Value(0))
            if attempt.outcome_id:
                Outcome.objects.filter(pk=attempt.outcome_id).update(**changes)
    attempt.fit = fits


def summary(yes: int | None, no: int | None) -> str:
    """Admin text, e.g. “%75 uydu (8 cevap)”."""
    yes, no = yes or 0, no or 0
    total = yes + no
    if not total:
        return "–"
    return _("%%%(percent)s uydu (%(total)s cevap)") % {
        "percent": round(100 * yes / total),
        "total": total,
    }
