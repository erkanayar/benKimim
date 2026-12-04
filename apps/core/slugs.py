"""Unique Turkish-aware slug generation for model instances."""

from .text import tr_slugify


def unique_slug(instance, source: str, *, field: str = "slug", scope: dict | None = None) -> str:
    """Return a slug from ``source`` that is unique among the model's rows.

    ``scope`` narrows the uniqueness check (e.g. ``{"quiz_id": 3}`` for per-quiz slugs).
    The current instance is excluded so re-saving keeps its slug.
    """
    model = type(instance)
    max_length = model._meta.get_field(field).max_length
    base = (tr_slugify(source) or "icerik")[:max_length].strip("-")
    queryset = model._default_manager.filter(**(scope or {}))
    if instance.pk:
        queryset = queryset.exclude(pk=instance.pk)

    candidate, counter = base, 2
    while queryset.filter(**{field: candidate}).exists():
        suffix = f"-{counter}"
        candidate = f"{base[: max_length - len(suffix)].rstrip('-')}{suffix}"
        counter += 1
    return candidate
