"""Creates the five legal pages from the drafts in apps/pages/legal_drafts/ (editable later)."""

from datetime import date
from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "legal_drafts"
PAGES = [
    (
        "privacy",
        "Gizlilik Politikası",
        "benkimim? hangi bilgileri neden işler, ne kadar saklar ve hakların neler?",
    ),
    (
        "kvkk",
        "KVKK Aydınlatma Metni",
        "6698 sayılı KVKK m.10 uyarınca benkimim? kullanıcıları için aydınlatma metni.",
    ),
    (
        "terms",
        "Kullanım Koşulları",
        "benkimim? kullanım koşulları: eğlence amaçlı sonuçlar, AI yorumları ve kurallar.",
    ),
    (
        "cookies",
        "Çerez Politikası",
        "benkimim? yalnızca zorunlu çerezleri kullanır; reklam veya takip çerezi yoktur.",
    ),
    (
        "contact",
        "İletişim",
        "benkimim? ile iletişim: öneri, hata bildirimi ve kişisel veri başvuruları.",
    ),
]


def create(apps, schema_editor):
    LegalPage = apps.get_model("pages", "LegalPage")
    for kind, title, description in PAGES:
        body = (DRAFTS / f"{kind}.txt").read_text(encoding="utf-8").strip()
        LegalPage.objects.get_or_create(
            kind=kind,
            defaults={
                "title": title,
                "description": description,
                "body": body,
                "last_updated": date(2026, 12, 6),
            },
        )


class Migration(migrations.Migration):
    dependencies = [("pages", "0001_initial")]

    operations = [migrations.RunPython(create, migrations.RunPython.noop)]
