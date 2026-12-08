"""Structured output for a personalized comment (docs/AI_INTEGRATION.md §3).

The schema sent to OpenAI only fixes the shape (strict mode, no extra keys). Lengths are
asked for in the prompt and checked here afterwards, with some slack, so a slightly long
answer is not thrown away (and paid for) for a few characters.
"""

from pydantic import BaseModel, ConfigDict

LIMITS = {
    "headline": 90,  # asked: <= 70
    "summary": (150, 800),  # asked: 250-600
}
# Diagnostic or clinical wording the comment must never use (lower-case, Turkish).
FORBIDDEN = ("teşhis", "tanı koy", "bozukluğ", "depresyon", "hastalığ", "ilaç", "terapiye")


class AIPersonalization(BaseModel):
    model_config = ConfigDict(extra="forbid")

    headline: str
    summary: str


class ContentError(ValueError):
    pass


def clean_content(parsed: AIPersonalization) -> dict:
    """Trim, check the business rules and return a plain dict for storage."""
    data = {"headline": parsed.headline.strip(), "summary": parsed.summary.strip()}
    if not data["headline"] or len(data["headline"]) > LIMITS["headline"]:
        raise ContentError("headline")
    low, high = LIMITS["summary"]
    if not low <= len(data["summary"]) <= high:
        raise ContentError("summary")
    text = f"{data['headline']} {data['summary']}"
    if any(word in text.casefold() for word in FORBIDDEN):
        raise ContentError("forbidden")
    return data
