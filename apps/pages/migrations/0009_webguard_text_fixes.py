"""Legal texts brought in line with the code (WebGuard audit, 2026-12-08).

- privacy: failed-login records also hold the browser (user agent) and the requested path,
  and are removed by the daily cleanup after the one-hour lockout (not after exactly 1 hour).
- kvkk: names the “uydu mu?” answer and the friend comparison, as the privacy policy does.
- terms: no “by using the site you accept” / “continuing means accepting changes” wording;
  liability for intent and gross negligence and consumer rights (6502) are kept.

Same rule as 0003–0008: a page is replaced only if it still holds the previous draft word
for word; a page edited in the admin is left alone.
"""

import datetime
import hashlib
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PREVIOUS = {  # sha256 of the stripped drafts as of pages.0008
    "privacy": "7e97bd32c89f03457f3d6b66d6cb5bf9287e2545a81f7e135ba8c74067074c69",
    "kvkk": "3b264cb09e149bcf8209a091f7793c02474410a241afd1c15714f5e1fea03cf2",
    "terms": "79b20f08a1b412ef0dc556275f2962e82752b15610d0c095449c1609776bda6a",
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
    dependencies = [("pages", "0008_result_feedback_notice")]

    operations = [migrations.RunPython(update, migrations.RunPython.noop)]
