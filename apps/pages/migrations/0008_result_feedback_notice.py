"""Privacy policy: the “Bu sonuç sana uydu mu?” answer and its anonymous totals (Faz 9).

Same rule as 0003–0007: the page is replaced only if it still holds the previous draft
word for word; a page edited in the admin is left alone.
"""

import datetime
import hashlib
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PREVIOUS = {  # sha256 of the stripped draft as of pages.0007
    "privacy": "f66d2a0e9be258b5dc39ae0cbe33b348d3f2496392adbba0a8829d8359145c10",
}
UPDATED = datetime.date(2026, 12, 8)


def _sha(text: str) -> str:
    return hashlib.sha256(text.strip().encode()).hexdigest()


def update(apps, schema_editor):
    LegalPage = apps.get_model("pages", "LegalPage")
    for page in LegalPage.objects.filter(kind__in=PREVIOUS):
        draft = (DRAFTS / f"{page.kind}.txt").read_text(encoding="utf-8").strip()
        if _sha(page.body) == PREVIOUS[page.kind]:
            page.body = draft
        # A fresh database is seeded with the newest draft by 0002: date it too.
        if page.body == draft:
            page.last_updated = max(page.last_updated, UPDATED)
            page.save(update_fields=["body", "last_updated", "updated_at"])


class Migration(migrations.Migration):
    dependencies = [("pages", "0007_friend_comparison_notice")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
