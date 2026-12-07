"""K6 changed from Brevo to Gmail SMTP: privacy and KVKK texts name the new processor.

Same rule as 0003: a page is replaced only if it still holds the 2026-12-07 (Brevo)
draft word for word; a page edited in the admin is left alone.
"""

import hashlib
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PREVIOUS = {  # sha256 of the stripped 2026-12-07 Brevo drafts
    "privacy": "53d88e22210d9db01d111a3e683e28b99d264074f05fd6c1f2cc4fadcd2dd567",
    "kvkk": "89aad4b37790c08cf4600170db6c9f17ed511950ac904616d215bb9af8543647",
}


def _sha(text: str) -> str:
    return hashlib.sha256(text.strip().encode()).hexdigest()


def update(apps, schema_editor):
    LegalPage = apps.get_model("pages", "LegalPage")
    for page in LegalPage.objects.filter(kind__in=PREVIOUS):
        if _sha(page.body) == PREVIOUS[page.kind]:
            page.body = (DRAFTS / f"{page.kind}.txt").read_text(encoding="utf-8").strip()
            page.save(update_fields=["body", "updated_at"])


class Migration(migrations.Migration):
    dependencies = [("pages", "0003_membership_legal_texts")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
