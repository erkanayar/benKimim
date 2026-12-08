"""Member data next to django.contrib.auth's User (docs/DATABASE.md, Phase 8)."""

from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.catalog.models import Quiz


class Profile(models.Model):
    """Created at sign-up. Superusers made with createsuperuser have none."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name=_("kullanıcı"),
    )
    display_name = models.CharField(_("görünen ad"), max_length=40, blank=True)
    # K12 (temporary): a "13 or older" statement, no birth date (data minimization).
    age_confirmed_at = models.DateTimeField(_("yaş beyanı"))
    terms_accepted_at = models.DateTimeField(_("koşulların kabulü"))
    # Which Kullanım Koşulları were accepted: the page's "son güncelleme" date at sign-up.
    # Empty for members who signed up before this was recorded (2026-12-08).
    terms_version = models.DateField(_("kabul edilen koşul sürümü"), null=True, blank=True)
    email_verified_at = models.DateTimeField(_("e-posta doğrulandı"), null=True, blank=True)
    # New address waiting for its confirmation link; kept here so the link carries no address.
    pending_email = models.EmailField(_("onay bekleyen e-posta"), blank=True, default="")

    class Meta:
        verbose_name = _("profil")
        verbose_name_plural = _("profiller")

    def __str__(self):
        return self.display_name or self.user.get_username()


class Favorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="favorites",
        verbose_name=_("kullanıcı"),
    )
    quiz = models.ForeignKey(
        Quiz, on_delete=models.CASCADE, related_name="favorites", verbose_name=_("test")
    )
    created_at = models.DateTimeField(_("eklenme"), auto_now_add=True)

    class Meta:
        verbose_name = _("favori")
        verbose_name_plural = _("favoriler")
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "quiz"], name="favorite_unique_user_quiz"),
        ]

    def __str__(self):
        return f"{self.user} → {self.quiz}"
