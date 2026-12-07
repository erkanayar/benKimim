"""Phase 8: legal texts now cover membership (apps/pages/legal_drafts/).

A page is replaced only if it still holds the 2026-12-06 draft word for word
(SHA-256 below); a page edited in the admin is left alone and must be updated
there by hand.
"""

import hashlib
from datetime import date
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
UPDATED = date(2026, 12, 7)
PREVIOUS = {  # sha256 of the stripped 2026-12-06 drafts
    "privacy": "be560bfa9ac1d13049169523451e43f44d154f8e4371860c4588843722e5fc24",
    "kvkk": "f435bdcd6a9ad950509f44648bbdd6f7c131deeb752e80c6048a4261e7f45081",
    "terms": "af1603e78e6a1473aba9db4ba9a09a033efe3a8a8b49236cb0b10083d2cd089e",
    "cookies": "697b28284c8d2bd025011ddc511e776c3ace6db8457a0831b9629535cf1ae87d",
    "contact": "8f718f2dd31e85837743a3032b0ddf70d5cc1ac7ce37761895bfe3795948ca3d",
}


def _sha(text: str) -> str:
    return hashlib.sha256(text.strip().encode()).hexdigest()


def update(apps, schema_editor):
    LegalPage = apps.get_model("pages", "LegalPage")
    for page in LegalPage.objects.filter(kind__in=PREVIOUS):
        new = (DRAFTS / f"{page.kind}.txt").read_text(encoding="utf-8").strip()
        if _sha(page.body) == PREVIOUS[page.kind]:
            page.body = new
        elif page.body.strip() != new:
            continue  # edited in the admin: keep it
        if page.last_updated < UPDATED:
            page.last_updated = UPDATED
        page.save(update_fields=["body", "last_updated", "updated_at"])


class Migration(migrations.Migration):
    dependencies = [("pages", "0002_seed_legal_pages")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
