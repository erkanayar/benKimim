from django import template
from django.conf import settings

from apps.ai.client import KEY_WARNING_DAYS, ai_available, key_days_left, key_rejected_recently

register = template.Library()


@register.inclusion_tag("admin/ai/key_warning.html")
def ai_key_warning():
    """AI notices on every admin page: key expiry (from 7 days before) and missing prices."""
    days = key_days_left()
    rejected = key_rejected_recently()
    expiring = days is not None and days <= KEY_WARNING_DAYS
    # With no prices every call costs 0, so AI_MONTHLY_BUDGET_USD can never stop anything.
    unpriced = ai_available() and not (
        settings.AI_PRICE_INPUT_PER_MTOK or settings.AI_PRICE_OUTPUT_PER_MTOK
    )
    return {
        "days": days,
        "rejected": rejected,
        "show_key": expiring or rejected,
        "unpriced": unpriced,
    }
