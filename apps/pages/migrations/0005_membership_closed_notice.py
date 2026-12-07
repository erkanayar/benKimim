"""Membership closed until the legal review (K14): privacy, KVKK and terms say so.

Same rule as 0003/0004: a page is replaced only if it still holds the previous draft
word for word; a page edited in the admin is left alone.
"""

import hashlib
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PREVIOUS = {  # sha256 of the stripped drafts as of pages.0004
    "privacy": "4569dc6be2bff42ffe7819c6d767235c2fda4c8bd587f2544460e754946dec7b",
    "kvkk": "7c499a708f433b3f51cdb28c2a80ac7788ce1660fb54ff5ddba7a675539df767",
    "terms": "1cbb2caf326e758568794c8d0367f43e24ddabb35bcadf4355eceea96919293d",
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
    dependencies = [("pages", "0004_gmail_email_provider")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
