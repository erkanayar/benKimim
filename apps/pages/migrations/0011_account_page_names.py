"""Legal texts: the "Hesabım" overview page was removed; account deletion and e-mail/name
changes live on "Hesap ayarları", results and favorites on their own pages.

Same rule as 0003–0010: the page is replaced only if it still holds the previous draft
word for word; a page edited in the admin is left alone.
"""

import datetime
import hashlib
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PREVIOUS = {  # sha256 of the stripped draft as of pages.0010
    "contact": "2b955820df38cd379d69d2da31767cb965a55da7e1bc2a03edf1cd69ad16a97c",
    "kvkk": "76709b4dec7ee7cf20976b95e2e6c164046dafca5554dc93e711c3ed7574bf35",
    "privacy": "d37c0e8945640491ff03db4006db0711f3d6d9ca53788d6746cd2730b7820a44",
    "terms": "b73b46a8944db0502729a2eb97655069ee1e7a2ea7d3af4a7dac6053fa573077",
}
UPDATED = datetime.date(2026, 12, 9)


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
    dependencies = [("pages", "0010_member_hint_cookie")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
