from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

from apps.core.models import TimeStampedModel


class LegalPage(TimeStampedModel):
    """Legal texts editable from the admin (docs/SECURITY_PRIVACY.md §9).

    The body is plain text, never HTML: "## " starts a heading, "- " a list item and a blank
    line a new paragraph (see legal.parse_body). Output is always auto-escaped.
    """

    class Kind(models.TextChoices):
        PRIVACY = "privacy", _("Gizlilik Politikası")
        KVKK = "kvkk", _("KVKK Aydınlatma Metni")
        TERMS = "terms", _("Kullanım Koşulları")
        COOKIES = "cookies", _("Çerez Politikası")
        CONTACT = "contact", _("İletişim")

    kind = models.CharField(_("sayfa"), max_length=16, choices=Kind, unique=True)
    title = models.CharField(_("başlık"), max_length=120)
    description = models.CharField(
        _("meta açıklaması"), max_length=160, help_text=_("Arama sonuçlarında görünen kısa özet.")
    )
    body = models.TextField(
        _("metin"),
        help_text=_(
            'Düz metin. "## " ile başlayan satır ara başlık, "- " ile başlayan satır madde '
            "olur; paragrafları boş satırla ayır. HTML yazma, olduğu gibi görünür."
        ),
    )
    last_updated = models.DateField(_("son güncelleme"))

    class Meta:
        verbose_name = _("yasal sayfa")
        verbose_name_plural = _("yasal sayfalar")
        ordering = ["kind"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse(f"pages:{self.kind}")
