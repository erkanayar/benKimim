from datetime import timedelta

from django import forms
from django.contrib import admin
from django.db.models import Count, Q, Sum
from django.utils import timezone
from django.utils.translation import gettext as _
from django.utils.translation import gettext_lazy

from . import prompts
from .client import ai_available, key_days_left
from .models import AICacheEntry, AIQuotaCounter, AIResult, AIUsage, PromptTemplate


class PromptTemplateForm(forms.ModelForm):
    class Meta:
        model = PromptTemplate
        fields = ["quiz", "system_prompt", "user_prompt_template", "max_output_tokens", "is_active"]

    def clean_user_prompt_template(self):
        text = self.cleaned_data["user_prompt_template"]
        prompts.validate_template(text)
        return text

    def clean_max_output_tokens(self):
        value = self.cleaned_data["max_output_tokens"]
        if not 100 <= value <= 1000:
            raise forms.ValidationError(_("100 ile 1000 arasında olmalı (maliyet sınırı)."))
        return value

    def clean(self):
        data = super().clean()
        if data.get("is_active") and not data.get("quiz"):
            others = PromptTemplate.objects.filter(quiz__isnull=True, is_active=True)
            if self.instance.pk:
                others = others.exclude(pk=self.instance.pk)
            if others.exists():
                raise forms.ValidationError(_("Zaten aktif bir varsayılan şablon var."))
        return data


@admin.register(PromptTemplate)
class PromptTemplateAdmin(admin.ModelAdmin):
    form = PromptTemplateForm
    list_display = ["__str__", "version", "max_output_tokens", "is_active", "updated_at"]
    list_filter = ["is_active"]
    autocomplete_fields = ["quiz"]
    readonly_fields = ["version", "updated_at"]

    def get_changeform_initial_data(self, request):
        # A new template starts from the built-in default (docs/AI_INTEGRATION.md §5).
        return {
            "system_prompt": prompts.DEFAULT_SYSTEM_PROMPT,
            "user_prompt_template": prompts.DEFAULT_USER_TEMPLATE,
            "max_output_tokens": prompts.DEFAULT_TEMPLATE.max_output_tokens,
        }


class ReadOnlyAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(AIResult)
class AIResultAdmin(ReadOnlyAdmin):
    list_display = [
        "attempt",
        "status",
        "source",
        "model",
        "prompt_version",
        "error_code",
        "created_at",
    ]
    list_filter = ["status", "source", "model"]
    list_select_related = ["attempt"]
    date_hierarchy = "created_at"


@admin.register(AICacheEntry)
class AICacheEntryAdmin(ReadOnlyAdmin):
    list_display = ["__str__", "quiz", "hit_count", "created_at", "last_used_at"]
    list_select_related = ["quiz"]


@admin.register(AIQuotaCounter)
class AIQuotaCounterAdmin(ReadOnlyAdmin):
    list_display = ["scope", "count", "cost_usd", "updated_at"]
    search_fields = ["scope"]


def _totals(queryset):
    return queryset.aggregate(
        calls=Count("id"),
        failed=Count("id", filter=~Q(status="ok")),
        input_tokens=Sum("input_tokens", default=0),
        output_tokens=Sum("output_tokens", default=0),
        cost=Sum("cost_usd", default=0),
    )


@admin.register(AIUsage)
class AIUsageAdmin(ReadOnlyAdmin):
    list_display = [
        "created_at",
        "quiz",
        "model",
        "status",
        "input_tokens",
        "output_tokens",
        "cost_usd",
        "latency_ms",
    ]
    list_filter = ["status", "model"]
    list_select_related = ["quiz"]
    date_hierarchy = "created_at"

    def changelist_view(self, request, extra_context=None):
        now = timezone.localtime()
        day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        month_start = day_start.replace(day=1)
        periods = [
            (gettext_lazy("Bugün"), day_start),
            (gettext_lazy("Bu ay"), month_start),
            (gettext_lazy("Son 30 gün"), now - timedelta(days=30)),
        ]
        rows = []
        for label, since in periods:
            usage = _totals(AIUsage.objects.filter(created_at__gte=since))
            results = AIResult.objects.filter(created_at__gte=since).aggregate(
                done=Count("id", filter=Q(status=AIResult.Status.DONE)),
                cached=Count("id", filter=Q(source=AIResult.Source.CACHE)),
                quota=Count("id", filter=Q(status=AIResult.Status.SKIPPED_QUOTA)),
            )
            calls = usage["calls"]
            rows.append(
                {
                    "label": label,
                    **usage,
                    **results,
                    "cache_rate": round(100 * results["cached"] / results["done"])
                    if results["done"]
                    else None,
                    "avg_in": round(usage["input_tokens"] / calls) if calls else None,
                    "avg_out": round(usage["output_tokens"] / calls) if calls else None,
                    "avg_cost": usage["cost"] / calls if calls else None,
                }
            )
        context = {
            "ai_stats": rows,
            "ai_enabled": ai_available(),
            "key_days_left": key_days_left(),
            **(extra_context or {}),
        }
        return super().changelist_view(request, extra_context=context)
