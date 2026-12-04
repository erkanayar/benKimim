"""Turkish-aware text helpers (slugs and search normalization)."""

from django.utils.text import slugify

# Turkish-specific case mapping: Python's str.lower() turns "I" into "i" and
# "İ" into "i̇" (i + combining dot), both wrong for Turkish.
_TR_LOWER = str.maketrans({"I": "ı", "İ": "i"})

# Fold Turkish (and circumflexed) letters to their ASCII base letter.
_TR_ASCII = str.maketrans(
    {
        "ı": "i",
        "ğ": "g",
        "ş": "s",
        "ç": "c",
        "ö": "o",
        "ü": "u",
        "â": "a",
        "î": "i",
        "û": "u",
    }
)


def tr_lower(value: str) -> str:
    """Lowercase a string using Turkish rules (I → ı, İ → i)."""
    return str(value).translate(_TR_LOWER).lower()


def tr_normalize(value: str) -> str:
    """Lowercase with Turkish rules and fold to ASCII letters, for search matching."""
    return tr_lower(value).translate(_TR_ASCII)


def tr_slugify(value: str) -> str:
    """Build a URL slug that keeps Turkish words readable.

    "Işık Ölçüsü" → "isik-olcusu", "İSTANBUL" → "istanbul".
    """
    return slugify(tr_normalize(value))
