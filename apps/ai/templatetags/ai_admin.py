from django import template

from apps.ai.client import KEY_WARNING_DAYS, key_days_left, key_rejected_recently

register = template.Library()


@register.inclusion_tag("admin/ai/key_warning.html")
def ai_key_warning():
    """Expiry notice for the OpenAI key on every admin page, from 7 days before."""
    days = key_days_left()
    rejected = key_rejected_recently()
    expiring = days is not None and days <= KEY_WARNING_DAYS
    return {"days": days, "rejected": rejected, "show": expiring or rejected}
