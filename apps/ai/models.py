"""AI personalization data (docs/DATABASE.md "ai.*"). No prompt or response text is logged."""

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.catalog.models import Quiz
from apps.core.models import TimeStampedModel
from apps.quizzes.models import QuizAttempt


class PromptTemplate(TimeStampedModel):
    """Admin-editable prompt; quiz=None is the default. ``version`` grows on every save."""

    quiz = models.OneToOneField(
        Quiz,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="prompt_template",
        verbose_name=_("test"),
        help_text=_("Boş bırakılırsa tüm AI'lı testler için varsayılan şablon olur."),
    )
    system_prompt = models.TextField(_("sistem talimatı"))
    user_prompt_template = models.TextField(
        _("kullanıcı mesajı şablonu"),
        help_text=_(
            "Kullanılabilir yer tutucular: {quiz_title}, {outcome_title}, {outcome_summary}, "
            "{trait_profile}, {answers}"
        ),
    )
    max_output_tokens = models.PositiveIntegerField(_("en fazla çıktı tokenı"), default=450)
    version = models.PositiveIntegerField(_("sürüm"), default=1, editable=False)
    is_active = models.BooleanField(_("aktif"), default=True)

    class Meta:
        verbose_name = _("prompt şablonu")
        verbose_name_plural = _("prompt şablonları")

    def __str__(self):
        return str(self.quiz) if self.quiz_id else str(_("Varsayılan şablon"))

    def save(self, *args, **kwargs):
        if self.pk:
            self.version = (
                PromptTemplate.objects.filter(pk=self.pk).values_list("version", flat=True).first()
                or 0
            ) + 1
        super().save(*args, **kwargs)


class AIResult(TimeStampedModel):
    class Status(models.TextChoices):
        PENDING = "pending", _("Hazırlanıyor")
        DONE = "done", _("Hazır")
        FAILED = "failed", _("Başarısız")
        SKIPPED_QUOTA = "skipped_quota", _("Kota doldu")

    class Source(models.TextChoices):
        GENERATED = "generated", _("Üretildi")
        CACHE = "cache", _("Önbellek")

    attempt = models.OneToOneField(
        QuizAttempt, on_delete=models.CASCADE, related_name="ai_result", verbose_name=_("çözüm")
    )
    status = models.CharField(_("durum"), max_length=16, choices=Status, default=Status.PENDING)
    content = models.JSONField(_("içerik"), default=dict, blank=True)
    prompt_version = models.PositiveIntegerField(_("prompt sürümü"), default=0)
    model = models.CharField(_("model"), max_length=80, blank=True)
    source = models.CharField(_("kaynak"), max_length=12, choices=Source, blank=True)
    error_code = models.CharField(_("hata kodu"), max_length=32, blank=True)

    class Meta:
        verbose_name = _("AI yorumu")
        verbose_name_plural = _("AI yorumları")
        indexes = [
            models.Index(fields=["status", "created_at"], name="airesult_status_created_idx")
        ]

    def __str__(self):
        return f"{self.attempt_id} · {self.get_status_display()}"


class AICacheEntry(models.Model):
    """Shared comment for an identical answer set (quiz + version + prompt + model)."""

    cache_key = models.CharField(_("anahtar"), max_length=64, unique=True)
    quiz = models.ForeignKey(
        Quiz, on_delete=models.CASCADE, related_name="ai_cache_entries", verbose_name=_("test")
    )
    content = models.JSONField(_("içerik"))
    hit_count = models.PositiveIntegerField(_("kullanım"), default=0)
    created_at = models.DateTimeField(_("oluşturulma"), auto_now_add=True)
    last_used_at = models.DateTimeField(_("son kullanım"), auto_now_add=True)

    class Meta:
        verbose_name = _("AI önbellek kaydı")
        verbose_name_plural = _("AI önbellek kayıtları")
        indexes = [models.Index(fields=["last_used_at"], name="aicache_last_used_idx")]

    def __str__(self):
        return self.cache_key[:12]


class AIUsage(models.Model):
    """One OpenAI call: tokens, estimated cost and latency. Never the prompt or reply text."""

    ai_result = models.ForeignKey(
        AIResult,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="usages",
        verbose_name=_("AI yorumu"),
    )
    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ai_usages",
        verbose_name=_("test"),
    )
    model = models.CharField(_("model"), max_length=80)
    input_tokens = models.PositiveIntegerField(_("girdi tokenı"), default=0)
    output_tokens = models.PositiveIntegerField(_("çıktı tokenı"), default=0)
    cost_usd = models.DecimalField(_("tahmini maliyet (USD)"), max_digits=10, decimal_places=6)
    latency_ms = models.PositiveIntegerField(_("süre (ms)"), default=0)
    status = models.CharField(_("durum"), max_length=32)
    created_at = models.DateTimeField(_("zaman"), auto_now_add=True)

    class Meta:
        verbose_name = _("AI kullanımı")
        verbose_name_plural = _("AI kullanımları")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["created_at"], name="aiusage_created_idx"),
            models.Index(fields=["quiz", "created_at"], name="aiusage_quiz_created_idx"),
        ]

    def __str__(self):
        return f"{self.model} · {self.status}"


class AIQuotaCounter(models.Model):
    """Atomic counters such as ``global:day:2026-12-05`` or ``global:month:2026-12``."""

    scope = models.CharField(_("kapsam"), max_length=120, unique=True)
    count = models.PositiveIntegerField(_("sayı"), default=0)
    cost_usd = models.DecimalField(
        _("tahmini maliyet (USD)"), max_digits=10, decimal_places=6, default=0
    )
    updated_at = models.DateTimeField(_("güncellenme"), auto_now=True)

    class Meta:
        verbose_name = _("AI kota sayacı")
        verbose_name_plural = _("AI kota sayaçları")

    def __str__(self):
        return self.scope
