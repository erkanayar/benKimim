"""Privacy policy: friend comparison shows outcome types to the invited friend (Faz 9).

Same rule as 0003–0006: the page is replaced only if it still holds the previous draft
word for word; a page edited in the admin is left alone.
"""

import hashlib
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PREVIOUS = {  # sha256 of the stripped draft as of pages.0006
    "privacy": "de856172f01bafdbe2af5e644a8cfffdc8ed37a1554ef56f7fc922935336649e",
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
    dependencies = [("pages", "0006_membership_optional_notice")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
