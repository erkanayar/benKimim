"""Admin forms: one-line-per-item lists, per-trait target fields, per-target weights."""

from django import forms
from django.utils.translation import gettext_lazy as _

from apps.core.forms import SafeImageModelForm

from .models import TRAIT_SCORE_MAX, TRAIT_SCORE_MIN, Option, OptionWeight, Outcome

WEIGHT_LIMIT = 100
TARGET_PREFIX = "target__"
WEIGHT_PREFIX = "w__"


class LinesField(forms.CharField):
    """A list of strings edited as one item per line."""

    widget = forms.Textarea(attrs={"rows": 3})

    def prepare_value(self, value):
        if isinstance(value, list):
            return "\n".join(value)
        return value

    def to_python(self, value):
        text = super().to_python(value) or ""
        return [line.strip() for line in text.splitlines() if line.strip()]


class OutcomeAdminForm(SafeImageModelForm):
    """Base form; ``target__<trait key>`` fields are added per quiz by the inline."""

    strengths = LinesField(
        label=_("güçlü yönler"), required=False, help_text=_("Her satıra bir madde.")
    )
    improvements = LinesField(
        label=_("geliştirilebilir yönler"), required=False, help_text=_("Her satıra bir madde.")
    )
    suggestions = LinesField(
        label=_("öneriler"), required=False, help_text=_("Her satıra bir madde.")
    )

    trait_keys: tuple[str, ...] = ()

    class Meta:
        model = Outcome
        exclude = ["target_profile"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        current = self.instance.target_profile or {}
        for key in self.trait_keys:
            self.fields[TARGET_PREFIX + key].initial = current.get(key)

    def clean(self):
        cleaned = super().clean()
        if self.trait_keys:
            self.instance.target_profile = {
                key: cleaned[TARGET_PREFIX + key]
                for key in self.trait_keys
                if cleaned.get(TARGET_PREFIX + key) is not None
            }
        return cleaned


def target_fields(trait_rows) -> dict[str, forms.Field]:
    return {
        TARGET_PREFIX + key: forms.IntegerField(
            label=_("hedef: %(name)s") % {"name": name},
            required=False,
            min_value=TRAIT_SCORE_MIN,
            max_value=TRAIT_SCORE_MAX,
            help_text=_("0–100"),
        )
        for key, name in trait_rows
    }


class OptionAdminForm(SafeImageModelForm):
    """Base form; ``w__o<id>`` / ``w__t<id>`` weight fields are added per quiz by the inline."""

    # (field name, "outcome" | "trait", target id)
    weight_targets: tuple[tuple[str, str, int], ...] = ()

    class Meta:
        model = Option
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk and self.weight_targets:
            existing = {(w.outcome_id, w.trait_id): w.weight for w in self.instance.weights.all()}
            for name, kind, target_id in self.weight_targets:
                key = (target_id, None) if kind == "outcome" else (None, target_id)
                self.fields[name].initial = existing.get(key)

    def save(self, commit=True):
        # Admin inline formsets always save with commit=True; weights need the option's pk.
        instance = super().save(commit=commit)
        if commit:
            self._save_weights()
        return instance

    def _save_weights(self):
        for name, kind, target_id in self.weight_targets:
            if name not in self.changed_data:
                continue
            lookup = {"option": self.instance, f"{kind}_id": target_id}
            value = self.cleaned_data.get(name)
            if value in (None, 0):
                OptionWeight.objects.filter(**lookup).delete()
            else:
                OptionWeight.objects.update_or_create(**lookup, defaults={"weight": value})


def weight_fields(targets) -> dict[str, forms.Field]:
    """``targets``: iterable of (field name, label)."""
    return {
        name: forms.IntegerField(
            label=label, required=False, min_value=-WEIGHT_LIMIT, max_value=WEIGHT_LIMIT
        )
        for name, label in targets
    }


class PreviewAnswersForm(forms.Form):
    """Admin preview: pick one option per question to test scoring."""

    def __init__(self, *args, snapshot_questions=(), **kwargs):
        super().__init__(*args, **kwargs)
        for question in snapshot_questions:
            self.fields[f"q{question.id}"] = forms.TypedChoiceField(
                label=question.text,
                coerce=int,
                widget=forms.RadioSelect,
                choices=[(option.id, option.text) for option in question.options.all()],
            )

    def answers(self) -> dict[int, int]:
        return {int(name[1:]): value for name, value in self.cleaned_data.items()}
