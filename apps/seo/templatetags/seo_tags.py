import json

from django import template
from django.core.serializers.json import DjangoJSONEncoder
from django.utils.html import _json_script_escapes, format_html
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def jsonld(value):
    """Print server-built structured data as ``<script type="application/ld+json">``.

    Same escaping as Django's ``json_script`` (<, >, & → unicode escapes), so the JSON
    cannot close the script element; Django offers no ld+json variant. The only
    ``mark_safe`` in the project: it marks the *escaped* JSON, never raw content.
    """
    escaped = json.dumps(value, cls=DjangoJSONEncoder, ensure_ascii=False).translate(
        _json_script_escapes
    )
    return format_html('<script type="application/ld+json">{}</script>', mark_safe(escaped))  # noqa: S308
