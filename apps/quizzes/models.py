import uuid

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils.translation import gettext_lazy as _

from apps.catalog.models import Quiz
from apps.core.images import IMAGE_VALIDATORS
from apps.core.models import TimeStampedModel
from apps.core.slugs import unique_slug

TRAIT_SCORE_MIN = 0
TRAIT_SCORE_MAX = 100


def _require_alt(instance, image_field: str, alt_field: str) -> None:
    if getattr(instance, image_field) and not getattr(instance, alt_field).strip():
        raise ValidationError({alt_field: _("Görsel varsa alternatif metin zorunludur.")})


def _validate_string_list(value, field: str) -> None:
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValidationError({field: _("Bir metin listesi olmalıdır.")})


class Question(TimeStampedModel):
    quiz = models.ForeignKey(
        Quiz, on_delete=models.CASCADE, related_name="questions", verbose_name=_("test")
    )
    text = models.CharField(_("soru"), max_length=300)
    image = models.ImageField(
        _("görsel"), upload_to="quizzes/questions/", blank=True, validators=IMAGE_VALIDATORS
    )
    image_alt = models.CharField(_("görsel alternatif metni"), max_length=150, blank=True)
    order = models.PositiveSmallIntegerField(_("sıra"), default=0)

    class Meta:
        ordering = ["quiz", "order", "id"]
        verbose_name = _("soru")
        verbose_name_plural = _("sorular")
        constraints = [
            models.UniqueConstraint(fields=["quiz", "order"], name="question_unique_order"),
        ]

    def __str__(self):
        return self.text

    def clean(self):
        super().clean()
        _require_alt(self, "image", "image_alt")


class Option(TimeStampedModel):
    question = models.ForeignKey(
        Question, on_delete=models.CASCADE, related_name="options", verbose_name=_("soru")
    )
    text = models.CharField(_("seçenek"), max_length=200)
    image = models.ImageField(
        _("görsel"), upload_to="quizzes/options/", blank=True, validators=IMAGE_VALIDATORS
    )
    image_alt = models.CharField(_("görsel alternatif metni"), max_length=150, blank=True)
    order = models.PositiveSmallIntegerField(_("sıra"), default=0)
    points = models.SmallIntegerField(
        _("puan"), default=0, help_text=_("Yalnızca klasik puanlama stratejisinde kullanılır.")
    )

    class Meta:
        ordering = ["question", "order", "id"]
        verbose_name = _("seçenek")
        verbose_name_plural = _("seçenekler")
        constraints = [
            models.UniqueConstraint(fields=["question", "order"], name="option_unique_order"),
        ]

    def __str__(self):
        return self.text

    def clean(self):
        super().clean()
        _require_alt(self, "image", "image_alt")


class Outcome(TimeStampedModel):
    quiz = models.ForeignKey(
        Quiz, on_delete=models.CASCADE, related_name="outcomes", verbose_name=_("test")
    )
    title = models.CharField(_("başlık"), max_length=120)
    slug = models.SlugField(_("slug"), max_length=140, blank=True)
    short_description = models.CharField(_("kısa açıklama"), max_length=280)
    long_description = models.TextField(_("uzun açıklama"), blank=True)
    image = models.ImageField(
        _("görsel"), upload_to="quizzes/outcomes/", blank=True, validators=IMAGE_VALIDATORS
    )
    image_alt = models.CharField(_("görsel alternatif metni"), max_length=150, blank=True)
    share_image = models.ImageField(
        _("paylaşım görseli (1200×630)"),
        upload_to="quizzes/share/",
        blank=True,
        validators=IMAGE_VALIDATORS,
    )
    strengths = models.JSONField(_("güçlü yönler"), default=list, blank=True)
    improvements = models.JSONField(_("geliştirilebilir yönler"), default=list, blank=True)
    suggestions = models.JSONField(_("öneriler"), default=list, blank=True)
    min_score = models.IntegerField(_("en düşük puan"), null=True, blank=True)
    max_score = models.IntegerField(_("en yüksek puan"), null=True, blank=True)
    target_profile = models.JSONField(_("hedef profil"), default=dict, blank=True)
    tie_break_order = models.PositiveSmallIntegerField(
        _("eşitlik sırası"), default=0, help_text=_("Eşitlikte küçük sayı kazanır.")
    )
    # "Bu sonuç sana uydu mu?" totals (Faz 9). Anonymous counts that outlive the attempts;
    # changed only with UPDATE ... F() so they never bump the quiz version (signals).
    fit_yes = models.PositiveIntegerField(_("“uydu” sayısı"), default=0, editable=False)
    fit_no = models.PositiveIntegerField(_("“uymadı” sayısı"), default=0, editable=False)

    class Meta:
        ordering = ["quiz", "tie_break_order", "id"]
        verbose_name = _("sonuç tipi")
        verbose_name_plural = _("sonuç tipleri")
        constraints = [
            models.UniqueConstraint(fields=["quiz", "slug"], name="outcome_unique_slug"),
        ]

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()
        _require_alt(self, "image", "image_alt")
        for field in ("strengths", "improvements", "suggestions"):
            _validate_string_list(getattr(self, field), field)
        if (
            self.min_score is not None
            and self.max_score is not None
            and self.min_score > self.max_score
        ):
            raise ValidationError(
                {"max_score": _("En yüksek puan, en düşük puandan küçük olamaz.")}
            )
        if not isinstance(self.target_profile, dict):
            raise ValidationError({"target_profile": _("Hedef profil bir sözlük olmalıdır.")})
        for key, value in self.target_profile.items():
            if (
                not isinstance(key, str)
                or isinstance(value, bool)
                or not isinstance(value, int)
                or not TRAIT_SCORE_MIN <= value <= TRAIT_SCORE_MAX
            ):
                raise ValidationError(
                    {"target_profile": _("Hedef profil değerleri 0–100 arası tam sayı olmalıdır.")}
                )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = unique_slug(self, self.title, scope={"quiz_id": self.quiz_id})
        super().save(*args, **kwargs)


class Trait(TimeStampedModel):
    quiz = models.ForeignKey(
        Quiz, on_delete=models.CASCADE, related_name="traits", verbose_name=_("test")
    )
    key = models.SlugField(_("anahtar"), max_length=40)
    name = models.CharField(_("ad"), max_length=80)
    description = models.CharField(_("açıklama"), max_length=280, blank=True)
    order = models.PositiveSmallIntegerField(_("sıra"), default=0)

    class Meta:
        ordering = ["quiz", "order", "id"]
        verbose_name = _("özellik")
        verbose_name_plural = _("özellikler")
        constraints = [
            models.UniqueConstraint(fields=["quiz", "key"], name="trait_unique_key"),
        ]

    def __str__(self):
        return self.name


class OptionWeight(models.Model):
    option = models.ForeignKey(
        Option, on_delete=models.CASCADE, related_name="weights", verbose_name=_("seçenek")
    )
    outcome = models.ForeignKey(
        Outcome,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="weights",
        verbose_name=_("sonuç tipi"),
    )
    trait = models.ForeignKey(
        Trait,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="weights",
        verbose_name=_("özellik"),
    )
    weight = models.SmallIntegerField(_("ağırlık"))

    class Meta:
        verbose_name = _("seçenek ağırlığı")
        verbose_name_plural = _("seçenek ağırlıkları")
        constraints = [
            models.CheckConstraint(
                condition=(
                    Q(outcome__isnull=False, trait__isnull=True)
                    | Q(outcome__isnull=True, trait__isnull=False)
                ),
                name="optionweight_outcome_xor_trait",
            ),
            models.UniqueConstraint(
                fields=["option", "outcome"], name="optionweight_unique_outcome"
            ),
            models.UniqueConstraint(fields=["option", "trait"], name="optionweight_unique_trait"),
        ]

    def __str__(self):
        target = self.outcome or self.trait
        return f"{self.option} → {target}: {self.weight}"

    def clean(self):
        super().clean()
        if (self.outcome_id is None) == (self.trait_id is None):
            raise ValidationError(
                _("Ağırlık ya bir sonuç tipine ya da bir özelliğe bağlanmalıdır.")
            )
        quiz_id = self.option.question.quiz_id
        target = self.outcome if self.outcome_id else self.trait
        if target.quiz_id != quiz_id:
            raise ValidationError(_("Ağırlığın hedefi seçenekle aynı teste ait olmalıdır."))


class QuizAttempt(TimeStampedModel):
    """A completed quiz with snapshots, so past results survive later edits (Phase 4)."""

    public_id = models.UUIDField(_("genel kimlik"), default=uuid.uuid4, unique=True, editable=False)
    quiz = models.ForeignKey(
        Quiz, on_delete=models.PROTECT, related_name="attempts", verbose_name=_("test")
    )
    quiz_version = models.PositiveIntegerField(_("test sürümü"))
    outcome = models.ForeignKey(
        Outcome,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="attempts",
        verbose_name=_("sonuç tipi"),
    )
    user = models.ForeignKey(  # a member's results go with their account
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="quiz_attempts",
        verbose_name=_("kullanıcı"),
    )
    answers = models.JSONField(_("cevaplar"), default=list)
    score_data = models.JSONField(_("puan verisi"), default=dict)
    outcome_snapshot = models.JSONField(_("sonuç anlık görüntüsü"), default=dict)
    answers_hash = models.CharField(_("cevap özeti"), max_length=64)
    client_key = models.CharField(_("istemci anahtarı"), max_length=64, blank=True)
    expires_at = models.DateTimeField(_("silinme zamanı"), null=True, blank=True)
    # Friend comparison (Faz 9): the owner shares /karsilastir/<compare_code>/; a friend's
    # attempt made through it points back here. Only outcome types are ever shown.
    compare_code = models.CharField(
        _("karşılaştırma kodu"), max_length=16, unique=True, null=True, blank=True
    )
    compared_with = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="comparisons",
        verbose_name=_("karşılaştırılan sonuç"),
    )
    fit = models.BooleanField(_("sonuç uydu mu"), null=True, blank=True)

    class Meta:
        verbose_name = _("test çözümü")
        verbose_name_plural = _("test çözümleri")
        indexes = [
            models.Index(fields=["quiz", "created_at"], name="attempt_quiz_created_idx"),
            models.Index(fields=["expires_at"], name="attempt_expires_idx"),
            models.Index(fields=["answers_hash"], name="attempt_answers_hash_idx"),
            models.Index(fields=["user", "-created_at"], name="attempt_user_created_idx"),
        ]

    def __str__(self):
        return str(self.public_id)
