from django import template

from apps.ai.client import KEY_WARNING_DAYS, key_days_left

register = template.Library()


@register.inclusion_tag("admin/ai/key_warning.html")
def ai_key_warning():
    """Expiry notice for the OpenAI key on every admin page, from 7 days before."""
    days = key_days_left()
    return {"days": days, "show": days is not None and days <= KEY_WARNING_DAYS}
