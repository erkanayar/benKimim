from datetime import timedelta

from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import F
from django.urls import reverse
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from apps.core.images import IMAGE_VALIDATORS, webp_variants
from apps.core.models import TimeStampedModel
from apps.core.slugs import unique_slug
from apps.core.text import tr_normalize

# Quizzes published within this window get the "Yeni" badge.
NEW_QUIZ_WINDOW = timedelta(days=14)


class Category(TimeStampedModel):
    class Color(models.TextChoices):
        BRAND = "brand", _("Lila")
        PINK = "pink", _("Pembe")
        SKY = "sky", _("Gök mavisi")
        MINT = "mint", _("Nane")
        PEACH = "peach", _("Şeftali")

    name = models.CharField(_("ad"), max_length=80)
    slug = models.SlugField(
        _("slug"),
        max_length=90,
        unique=True,
        blank=True,
        help_text=_("Boş bırakılırsa addan üretilir."),
    )
    description = models.TextField(_("açıklama"), blank=True)
    icon = models.CharField(_("ikon"), max_length=40, blank=True)
    color = models.CharField(_("renk"), max_length=20, choices=Color, default=Color.BRAND)
    sort_order = models.PositiveSmallIntegerField(_("sıra"), default=0, db_index=True)
    is_active = models.BooleanField(_("aktif"), default=True)
    seo_title = models.CharField(_("SEO başlığı"), max_length=70, blank=True)
    seo_description = models.CharField(_("SEO açıklaması"), max_length=160, blank=True)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name = _("kategori")
        verbose_name_plural = _("kategoriler")

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("catalog:category", args=[self.slug])

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(self, self.name)
        super().save(*args, **kwargs)


class Quiz(TimeStampedModel):
    class Status(models.TextChoices):
        DRAFT = "draft", _("Taslak")
        PUBLISHED = "published", _("Yayında")
        ARCHIVED = "archived", _("Arşivde")

    # Values must match the engine registry keys (apps/quizzes/engine/registry.py).
    class ScoringStrategy(models.TextChoices):
        RANGE = "range", _("Klasik puanlama (puan aralığı)")
        OUTCOME_MATCH = "outcome_match", _("Kategori eşleştirme")
        TRAIT_PROFILE = "trait_profile", _("Özellik profili")

    class ResultLayout(models.TextChoices):
        CARD = "card", _("Kart")
        PROFILE = "profile", _("Profil")
        MATCH_LIST = "match_list", _("Eşleşme listesi")

    class AIMode(models.TextChoices):
        OFF = "off", _("Kapalı")
        ENRICH = "enrich", _("Kişiselleştirilmiş yorum")

    class ContentType(models.TextChoices):
        ENTERTAINMENT = "entertainment", _("Eğlence")
        SELF_REFLECTION = "self_reflection", _("Kendini keşif")

    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="quizzes", verbose_name=_("kategori")
    )
    title = models.CharField(_("başlık"), max_length=120)
    slug = models.SlugField(
        _("slug"),
        max_length=140,
        unique=True,
        blank=True,
        help_text=_("Boş bırakılırsa başlıktan üretilir."),
    )
    short_description = models.CharField(_("kısa açıklama"), max_length=200)
    description = models.TextField(_("açıklama"), blank=True)
    cover_image = models.ImageField(
        _("kapak görseli"), upload_to="quizzes/covers/", blank=True, validators=IMAGE_VALIDATORS
    )
    cover_alt = models.CharField(_("kapak alternatif metni"), max_length=150, blank=True)
    # Responsive WebP copies, generated on upload (see Quiz.save / build_cover_variants).
    cover_480 = models.ImageField(upload_to="quizzes/covers/", blank=True, editable=False)
    cover_960 = models.ImageField(upload_to="quizzes/covers/", blank=True, editable=False)
    cover_1440 = models.ImageField(upload_to="quizzes/covers/", blank=True, editable=False)
    cover_width = models.PositiveSmallIntegerField(null=True, blank=True, editable=False)
    cover_height = models.PositiveSmallIntegerField(null=True, blank=True, editable=False)
    status = models.CharField(
        _("durum"), max_length=12, choices=Status, default=Status.DRAFT, db_index=True
    )
    published_at = models.DateTimeField(_("yayın tarihi"), null=True, blank=True)
    is_featured = models.BooleanField(_("öne çıkan"), default=False, db_index=True)
    estimated_minutes = models.PositiveSmallIntegerField(_("tahmini süre (dk)"), default=3)
    question_count = models.PositiveSmallIntegerField(_("soru sayısı"), default=0, editable=False)
    completion_count = models.PositiveIntegerField(_("çözülme sayısı"), default=0, editable=False)
    scoring_strategy = models.CharField(
        _("puanlama stratejisi"),
        max_length=20,
        choices=ScoringStrategy,
        default=ScoringStrategy.OUTCOME_MATCH,
    )
    result_layout = models.CharField(
        _("sonuç düzeni"), max_length=20, choices=ResultLayout, default=ResultLayout.CARD
    )
    ai_mode = models.CharField(_("AI modu"), max_length=10, choices=AIMode, default=AIMode.OFF)
    content_type_note = models.CharField(
        _("içerik türü"), max_length=20, choices=ContentType, default=ContentType.ENTERTAINMENT
    )
    version = models.PositiveIntegerField(_("sürüm"), default=1, editable=False)
    seo_title = models.CharField(_("SEO başlığı"), max_length=70, blank=True)
    seo_description = models.CharField(_("SEO açıklaması"), max_length=160, blank=True)
    og_image = models.ImageField(
        _("paylaşım görseli"), upload_to="quizzes/og/", blank=True, validators=IMAGE_VALIDATORS
    )
    search_text = models.TextField(_("arama metni"), blank=True, editable=False)

    class Meta:
        ordering = ["-published_at", "-id"]
        verbose_name = _("test")
        verbose_name_plural = _("testler")
        indexes = [
            models.Index(fields=["status", "-published_at"], name="quiz_status_published_idx"),
            models.Index(fields=["status", "-completion_count"], name="quiz_status_popular_idx"),
            models.Index(fields=["category", "status"], name="quiz_category_status_idx"),
            models.Index(fields=["is_featured", "status"], name="quiz_featured_status_idx"),
        ]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("catalog:quiz_detail", args=[self.slug])

    @property
    def is_published(self) -> bool:
        return self.status == self.Status.PUBLISHED

    def clean(self):
        super().clean()
        if self.cover_image and not self.cover_alt.strip():
            raise ValidationError(
                {"cover_alt": _("Kapak görseli varsa alternatif metin zorunludur.")}
            )

    def build_search_text(self) -> str:
        parts = [self.title, self.short_description, self.description]
        return " ".join(tr_normalize(part) for part in parts if part)

    @property
    def is_new(self) -> bool:
        return bool(self.published_at) and timezone.now() - self.published_at <= NEW_QUIZ_WINDOW

    @property
    def cover_srcset(self) -> str:
        if not (self.cover_480 and self.cover_960):
            return ""
        srcset = f"{self.cover_480.url} 480w, {self.cover_960.url} 960w"
        if self.cover_1440:  # covers built before 2026-12-08 have no 1440 px copy
            srcset += f", {self.cover_1440.url} 1440w"
        return srcset

    @property
    def cover_src(self) -> str:
        if self.cover_480:
            return self.cover_480.url
        return self.cover_image.url if self.cover_image else ""

    @property
    def cover_large_url(self) -> str:
        """Largest web copy of the cover (share previews)."""
        if self.cover_1440:
            return self.cover_1440.url
        if self.cover_960:
            return self.cover_960.url
        return self.cover_image.url if self.cover_image else ""

    def build_cover_variants(self) -> None:
        """(Re)build the 480/960/1440 px WebP copies from ``cover_image``; clear them without
        one. Sharp copies matter: the flat-colour illustrations show compression and
        upscaling blur easily (2026-12-08)."""
        if not self.cover_image:
            self.cover_480 = self.cover_960 = self.cover_1440 = None
            self.cover_width = self.cover_height = None
            return
        variants, (width, height) = webp_variants(self.cover_image)
        self.cover_480.save(variants[480].name, variants[480], save=False)
        self.cover_960.save(variants[960].name, variants[960], save=False)
        self.cover_1440.save(variants[1440].name, variants[1440], save=False)
        self.cover_width, self.cover_height = width, height

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(self, self.title)
        self.search_text = self.build_search_text()
        new_cover = bool(self.cover_image) and not self.cover_image._committed
        if new_cover or (not self.cover_image and self.cover_480):
            self.build_cover_variants()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None and {"title", "short_description", "description"} & set(
            update_fields
        ):
            kwargs["update_fields"] = {*update_fields, "search_text"}
        slug_may_change = self.pk and (update_fields is None or "slug" in update_fields)
        old_slug = (
            type(self).objects.filter(pk=self.pk).values_list("slug", flat=True).first()
            if slug_may_change
            else None
        )
        super().save(*args, **kwargs)
        if old_slug is not None:
            self._record_slug_change(old_slug)

    def _record_slug_change(self, old_slug: str) -> None:
        """Keep old addresses working with a 301 (docs/SEO.md §2)."""
        # The current slug is live again, so it can no longer be a redirect source.
        QuizSlugHistory.objects.filter(old_slug=self.slug).delete()
        if old_slug != self.slug:
            QuizSlugHistory.objects.update_or_create(old_slug=old_slug, defaults={"quiz": self})

    def refresh_question_count(self) -> None:
        count = self.questions.count()
        type(self).objects.filter(pk=self.pk).update(question_count=count)
        self.question_count = count

    def bump_version_if_published(self) -> None:
        """Content of a live quiz changed: invalidate client progress and AI cache keys."""
        type(self).objects.filter(pk=self.pk, status=self.Status.PUBLISHED).update(
            version=F("version") + 1
        )


class QuizSlugHistory(models.Model):
    """A former quiz slug; /test/<old>/... answers 301 to the current address."""

    quiz = models.ForeignKey(
        Quiz, on_delete=models.CASCADE, related_name="slug_history", verbose_name=_("test")
    )
    old_slug = models.SlugField(_("eski slug"), max_length=140, unique=True)
    created_at = models.DateTimeField(_("değişme zamanı"), auto_now_add=True)

    class Meta:
        verbose_name = _("eski test adresi")
        verbose_name_plural = _("eski test adresleri")
        ordering = ["-created_at"]

    def __str__(self):
        return self.old_slug
