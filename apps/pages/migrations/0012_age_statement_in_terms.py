"""Legal texts: signup has one box ("Kullanım Koşulları'nı okudum ve kabul ediyorum.");
the 13+ statement (K12) is made by accepting the Terms, which state the age rule.

Same rule as 0003–0011: the page is replaced only if it still holds the previous draft
word for word; a page edited in the admin is left alone.
"""

import datetime
import hashlib
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PREVIOUS = {  # sha256 of the stripped draft as of pages.0011
    "kvkk": "b029e57175f7cf150d2fbd128b8de970353aada17c91384f548b5115ca2c0859",
    "privacy": "4dda30e9480a288511eed9459d837dc9e660dd05a21b9a956889268a8584d3be",
    "terms": "4353fa7c6382db404edfdbe6f7aa22de9405b9ff4ab504a81b3302c6051e5712",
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
    dependencies = [("pages", "0011_account_page_names")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
