"""Membership stays open and optional: privacy, KVKK and terms say so (replaces 0005 note).

Same rule as 0003/0004: a page is replaced only if it still holds the previous draft
word for word; a page edited in the admin is left alone.
"""

import hashlib
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PREVIOUS = {  # sha256 of the stripped drafts as of pages.0005
    "privacy": "1bb77adc1767234c9ff2e2bbf69f57c8354ab4873972d4711c4127c37d6c59ac",
    "kvkk": "205812c7125773a93879b94dcf61aece90c28b714b69af5360e79d0cb9a8d61a",
    "terms": "2647ed8fdcc85c16a6fc9ff64e6d6eaf21f7c9e8446f417eda3990d6d0945b96",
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
    dependencies = [("pages", "0005_membership_closed_notice")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
