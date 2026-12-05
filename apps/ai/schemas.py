"""Structured output for a personalized comment (docs/AI_INTEGRATION.md §3).

The schema sent to OpenAI only fixes the shape (strict mode, no extra keys). Lengths are
asked for in the prompt and checked here afterwards, with some slack, so a slightly long
answer is not thrown away (and paid for) for a few characters.
"""

from pydantic import BaseModel, ConfigDict

LIMITS = {
    "headline": 90,  # asked: <= 70
    "summary": (150, 800),  # asked: 250-600
    "item": 140,  # asked: <= 100 per list item
}
LIST_COUNTS = {"strengths": (1, 3), "growth_areas": (1, 2), "tips": (1, 3)}
# Diagnostic or clinical wording the comment must never use (lower-case, Turkish).
FORBIDDEN = ("teşhis", "tanı koy", "bozukluğ", "depresyon", "hastalığ", "ilaç", "terapiye")


class AIPersonalization(BaseModel):
    model_config = ConfigDict(extra="forbid")

    headline: str
    summary: str
    strengths: list[str]
    growth_areas: list[str]
    tips: list[str]


class ContentError(ValueError):
    pass


def clean_content(parsed: AIPersonalization) -> dict:
    """Trim, check the business rules and return a plain dict for storage."""
    data = {
        "headline": parsed.headline.strip(),
        "summary": parsed.summary.strip(),
        **{
            key: [item.strip() for item in getattr(parsed, key) if item.strip()]
            for key in LIST_COUNTS
        },
    }
    if not data["headline"] or len(data["headline"]) > LIMITS["headline"]:
        raise ContentError("headline")
    low, high = LIMITS["summary"]
    if not low <= len(data["summary"]) <= high:
        raise ContentError("summary")
    for key, (least, most) in LIST_COUNTS.items():
        items = data[key]
        if not least <= len(items) <= most or any(len(i) > LIMITS["item"] for i in items):
            raise ContentError(key)
    text = " ".join([data["headline"], data["summary"], *sum((data[k] for k in LIST_COUNTS), [])])
    if any(word in text.casefold() for word in FORBIDDEN):
        raise ContentError("forbidden")
    return data
