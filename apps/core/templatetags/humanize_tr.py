from django import template
from django.utils.formats import number_format

register = template.Library()


@register.filter
def compact_number(value):
    """Short Turkish counts: 950 → "950", 1250 → "1,3 B", 2_400_000 → "2,4 Mn"."""
    try:
        number = int(value)
    except TypeError, ValueError:
        return value
    for limit, suffix in ((1_000_000, "Mn"), (1_000, "B")):
        if number >= limit:
            short = round(number / limit, 1)
            text = number_format(short, decimal_pos=0 if short.is_integer() else 1)
            return f"{text} {suffix}"
    return str(number)
