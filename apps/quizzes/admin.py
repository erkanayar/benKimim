from django.contrib import admin, messages
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Sum
from django.shortcuts import get_object_or_404, redirect
from django.template.response import TemplateResponse
from django.urls import path, reverse
from django.utils.html import format_html
from django.utils.translation import gettext as _
from django.utils.translation import gettext_lazy, ngettext

from apps.catalog.models import Quiz
from apps.core.forms import SafeImageModelForm

from . import engine, feedback
from .forms import (
    TARGET_PREFIX,
    WEIGHT_PREFIX,
    OptionAdminForm,
    OutcomeAdminForm,
    PreviewAnswersForm,
    target_fields,
    weight_fields,
)
from .models import Option, Outcome, Question, QuizAttempt, Trait
from .services import (
    PublishError,
    build_snapshot,
    ensure_still_valid,
    publish_quiz,
    unpublish_quiz,
    validate_quiz,
)

RANGE = Quiz.ScoringStrategy.RANGE
TRAIT_PROFILE = Quiz.ScoringStrategy.TRAIT_PROFILE


def report_live_edit(request, quiz):
    """After editing a live quiz, pull it back to draft if it became invalid."""
    report = ensure_still_valid(quiz)
    if report is not None and not report.is_valid:
        messages.error(
            request,
            _("“%(quiz)s” artık geçerli değil ve taslağa alındı: %(errors)s")
            % {"quiz": quiz, "errors": " · ".join(report.errors)},
        )


# --- Quiz ------------------------------------------------------------------------------


class QuestionInline(admin.TabularInline):
    model = Question
    fields = ["order", "text"]
    extra = 0
    show_change_link = True
    verbose_name_plural = gettext_lazy(
        "Sorular · şıkları ve puanları düzenlemek için sorunun yanındaki “Değiştir”e tıkla"
    )


class TraitInline(admin.TabularInline):
    model = Trait
    fields = ["order", "key", "name", "description"]
    extra = 0
    verbose_name_plural = gettext_lazy(
        "Özellikler · profilin eksenleri (ör. içe dönük ↔ dışa dönük); anahtar kısa ve sabit kalsın"
    )


class OutcomeInline(admin.StackedInline):
    model = Outcome
    form = OutcomeAdminForm
    extra = 0
    verbose_name_plural = gettext_lazy("Sonuç tipleri · çözen kişinin göreceği sonuçlar")
    readonly_fields = ["feedback_summary"]

    outcome_fields = [
        "title",
        "slug",
        "short_description",
        "long_description",
        ("image", "image_alt"),
        "share_image",
        "strengths",
        "improvements",
        "suggestions",
        "tie_break_order",
        "feedback_summary",
    ]

    @admin.display(description=gettext_lazy("“Bu sonuç sana uydu mu?”"))
    def feedback_summary(self, obj):
        return feedback.summary(obj.fit_yes, obj.fit_no)

    def _traits(self, quiz):
        if quiz is None or quiz.scoring_strategy != TRAIT_PROFILE:
            return []
        return list(quiz.traits.values_list("key", "name"))

    def get_fields(self, request, obj=None):
        fields = list(self.outcome_fields)
        if obj is not None and obj.scoring_strategy == RANGE:
            fields.append(("min_score", "max_score"))
        fields += [TARGET_PREFIX + key for key, _name in self._traits(obj)]
        return fields

    def get_formset(self, request, obj=None, **kwargs):
        traits = self._traits(obj)
        attrs = {"trait_keys": tuple(key for key, _name in traits), **target_fields(traits)}
        kwargs["form"] = type("QuizOutcomeForm", (self.form,), attrs)
        return super().get_formset(request, obj, **kwargs)


class QuizAdminForm(SafeImageModelForm):
    class Meta:
        model = Quiz
        fields = "__all__"
        # Admin-only guidance; kept off the model so no migration is needed.
        help_texts = {
            "category": gettext_lazy("Test listesinde ve menüde hangi rafta görüneceği."),
            "title": gettext_lazy("Soru gibi ve kısa: “Hangi mevsimsin?”. En fazla 120 karakter."),
            "short_description": gettext_lazy(
                "Kartta başlığın altında görünür. Tek cümle, en fazla 200 karakter."
            ),
            "description": gettext_lazy("Test sayfasında “Teste başla”nın altında görünür."),
            "cover_image": gettext_lazy(
                "Kare ya da 4:3, en az 1440 px genişlik önerilir. Küçük kopyalar otomatik üretilir."
            ),
            "cover_alt": gettext_lazy(
                "Görseli göremeyenler için kısa betimleme. Kapak varsa zorunlu."
            ),
            "og_image": gettext_lazy("Paylaşımda çıkan görsel (1200×630). Boşsa kapak kullanılır."),
            "scoring_strategy": gettext_lazy(
                "Kategori eşleştirme: her şık sonuç tiplerine puan verir, en yüksek kazanır. "
                "Özellik profili: şıklar eksenlere puan verir, en yakın profil kazanır. "
                "Klasik: şık puanları toplanır, puan aralığına düşen sonuç çıkar."
            ),
            "result_layout": gettext_lazy(
                "Sonuç sayfasındaki ek bölüm: kart, profil çubukları "
                "ya da eşleşme yüzdeleri listesi."
            ),
            "ai_mode": gettext_lazy(
                "Açıksa sonuç sayfasında “Sana özel yorumu göster” düğmesi çıkar; "
                "yorum yalnızca düğmeye basılınca üretilir."
            ),
            "content_type_note": gettext_lazy("Test sayfasındaki “Bu test hakkında” notunu seçer."),
            "is_featured": gettext_lazy("Ana sayfada büyük kartla öne çıkar."),
            "estimated_minutes": gettext_lazy("Kartta “3 dk” gibi görünür."),
            "seo_title": gettext_lazy("Boşsa test başlığı kullanılır. En fazla 70 karakter."),
            "seo_description": gettext_lazy(
                "Google sonuçlarında görünen açıklama. Boşsa kısa açıklama kullanılır."
            ),
        }


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    form = QuizAdminForm
    change_form_template = "admin/quizzes/quiz/change_form.html"
    list_display = [
        "title",
        "category",
        "status_badge",
        "scoring_strategy",
        "question_count",
        "completion_count",
        "version",
        "fit_rate",
        "is_featured",
        "published_at",
        "preview_link",
    ]
    list_filter = ["status", "category", "scoring_strategy", "ai_mode", "is_featured"]
    list_select_related = ["category"]
    search_fields = ["title", "slug", "short_description"]
    readonly_fields = ["status", "published_at", "version", "question_count", "completion_count"]
    prepopulated_fields = {"slug": ["title"]}
    actions = ["validate_selected", "publish_selected", "unpublish_selected"]
    fieldsets = [
        (
            gettext_lazy("1 · Temel bilgiler"),
            {
                "fields": ["category", "title", "slug", "short_description", "description"],
                "description": gettext_lazy(
                    "Ziyaretçinin kartta ve test sayfasında gördüğü metinler."
                ),
            },
        ),
        (
            gettext_lazy("2 · Görseller"),
            {
                "fields": [("cover_image", "cover_alt"), "og_image"],
                "description": gettext_lazy(
                    "Yüklenen görseller güvenlik için yeniden kodlanır; WebP kopyaları otomatik."
                ),
            },
        ),
        (
            gettext_lazy("3 · Puanlama ve sonuç"),
            {
                "fields": [
                    "scoring_strategy",
                    ("result_layout", "content_type_note"),
                    "ai_mode",
                ],
                "description": gettext_lazy(
                    "Strateji kaydedildikten sonra sayfanın altında ona göre alanlar açılır "
                    "(özellikler, sonuç tiplerinin hedefleri ya da puan aralıkları). "
                    "Yayındaki bir testte stratejiyi değiştirme."
                ),
            },
        ),
        (
            gettext_lazy("4 · Yayın ve görünürlük"),
            {
                "fields": [
                    ("is_featured", "estimated_minutes"),
                    ("status", "published_at"),
                    ("version", "question_count", "completion_count"),
                ],
                "description": gettext_lazy(
                    "Durum buradan değişmez: yukarıdaki “Ön izle / doğrula / yayınla” "
                    "düğmesiyle testi dene, hataları gör ve yayınla."
                ),
            },
        ),
        (
            gettext_lazy("5 · Arama motorları (isteğe bağlı)"),
            {"fields": ["seo_title", "seo_description"], "classes": ["collapse"]},
        ),
    ]

    def get_queryset(self, request):
        return (
            super()
            .get_queryset(request)
            .annotate(fit_yes_total=Sum("outcomes__fit_yes"), fit_no_total=Sum("outcomes__fit_no"))
        )

    @admin.display(description=gettext_lazy("uydu mu?"))
    def fit_rate(self, obj):
        return feedback.summary(obj.fit_yes_total, obj.fit_no_total)

    @admin.display(description=gettext_lazy("durum"), ordering="status")
    def status_badge(self, obj):
        return format_html(
            '<span class="bk-tag bk-status-{}">{}</span>', obj.status, obj.get_status_display()
        )

    @admin.display(description="")
    def preview_link(self, obj):
        url = reverse(f"admin:{self.opts.app_label}_{self.opts.model_name}_preview", args=[obj.pk])
        return format_html('<a href="{}">{}</a>', url, _("Ön izle"))

    def get_inlines(self, request, obj):
        if obj is None:
            return []
        inlines = [QuestionInline, OutcomeInline]
        if obj.scoring_strategy == TRAIT_PROFILE:
            inlines.insert(1, TraitInline)
        return inlines

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        if change:
            report_live_edit(request, form.instance)

    def change_view(self, request, object_id, form_url="", extra_context=None):
        quiz = self.get_object(request, object_id)
        if request.method == "GET" and quiz is not None and quiz.is_published:
            attempts = quiz.attempts.count()
            if attempts:
                messages.warning(
                    request,
                    ngettext(
                        "Bu test yayında ve %(n)s kez çözüldü. Soru/seçenek silmek yerine "
                        "düzenleyin; her değişiklik test sürümünü artırır.",
                        "Bu test yayında ve %(n)s kez çözüldü. Soru/seçenek silmek yerine "
                        "düzenleyin; her değişiklik test sürümünü artırır.",
                        attempts,
                    )
                    % {"n": attempts},
                )
        return super().change_view(request, object_id, form_url, extra_context)

    # Actions ------------------------------------------------------------------------

    @admin.action(description=gettext_lazy("Seçili testleri doğrula"))
    def validate_selected(self, request, queryset):
        for quiz in queryset.select_related("category"):
            self._message_report(request, quiz, validate_quiz(quiz))

    @admin.action(description=gettext_lazy("Seçili testleri yayınla"), permissions=["change"])
    def publish_selected(self, request, queryset):
        for quiz in queryset.select_related("category"):
            self._publish(request, quiz)

    @admin.action(
        description=gettext_lazy("Seçili testleri yayından kaldır (arşivle)"),
        permissions=["change"],
    )
    def unpublish_selected(self, request, queryset):
        count = 0
        for quiz in queryset.filter(status=Quiz.Status.PUBLISHED):
            unpublish_quiz(quiz)
            count += 1
        self.message_user(
            request, _("%(n)s test yayından kaldırıldı.") % {"n": count}, messages.SUCCESS
        )

    def _publish(self, request, quiz):
        try:
            report = publish_quiz(quiz)
        except PublishError as exc:
            self._message_report(request, quiz, exc.report, prefix=_("Yayınlanamadı"))
            return False
        self.message_user(request, _("“%(quiz)s” yayında.") % {"quiz": quiz}, messages.SUCCESS)
        for warning in report.warnings:
            self.message_user(request, f"{quiz}: {warning}", messages.WARNING)
        return True

    def _message_report(self, request, quiz, report, prefix=None):
        if report.is_valid:
            self.message_user(
                request,
                _("“%(quiz)s” doğrulandı, yayına hazır.") % {"quiz": quiz},
                messages.SUCCESS,
            )
        else:
            label = prefix or _("Hatalar")
            self.message_user(
                request,
                f"{quiz} — {label}: " + " · ".join(report.errors),
                messages.ERROR,
            )
        for warning in report.warnings:
            self.message_user(request, f"{quiz}: {warning}", messages.WARNING)

    # Preview ------------------------------------------------------------------------

    def get_urls(self):
        return [
            path(
                "<path:object_id>/preview/",
                self.admin_site.admin_view(self.preview_view),
                name=f"{self.opts.app_label}_{self.opts.model_name}_preview",
            ),
            *super().get_urls(),
        ]

    def preview_view(self, request, object_id):
        quiz = get_object_or_404(Quiz.objects.select_related("category"), pk=object_id)
        if not self.has_view_or_change_permission(request, quiz):
            raise PermissionDenied
        questions = quiz.questions.prefetch_related("options")
        result = None
        form = PreviewAnswersForm(snapshot_questions=questions)

        if request.method == "POST":
            if not self.has_change_permission(request, quiz):
                raise PermissionDenied
            action = request.POST.get("action")
            if action == "publish":
                self._publish(request, quiz)
                return redirect(request.path)
            if action == "unpublish":
                unpublish_quiz(quiz)
                self.message_user(request, _("Test yayından kaldırıldı."), messages.SUCCESS)
                return redirect(request.path)
            form = PreviewAnswersForm(request.POST, snapshot_questions=questions)
            if form.is_valid():
                result = self._preview_score(request, quiz, form.answers())

        context = {
            **self.admin_site.each_context(request),
            "opts": self.opts,
            "title": _("Ön izleme: %(quiz)s") % {"quiz": quiz},
            "quiz": quiz,
            "report": validate_quiz(quiz),
            "form": form,
            "outcomes": quiz.outcomes.all(),
            "result": result,
            "can_change": self.has_change_permission(request, quiz),
        }
        return TemplateResponse(request, "admin/quizzes/quiz/preview.html", context)

    def _preview_score(self, request, quiz, answers):
        try:
            score = engine.score(build_snapshot(quiz), answers)
        except (engine.ScoringError, engine.InvalidAnswers) as exc:
            self.message_user(
                request, _("Puanlanamadı: %(error)s") % {"error": exc}, messages.ERROR
            )
            return None
        titles = dict(quiz.outcomes.values_list("id", "title"))
        return {
            "outcome": quiz.outcomes.get(pk=score.outcome_id),
            "score": score,
            "outcome_scores": [(titles.get(k, k), v) for k, v in score.outcome_scores.items()],
            "matches": [
                (titles.get(m["outcome_id"]), m["percent"]) for m in score.match_percentages
            ],
        }


# --- Question + options with weight matrix ----------------------------------------------


class OptionInline(admin.TabularInline):
    model = Option
    form = OptionAdminForm
    extra = 2
    verbose_name_plural = gettext_lazy(
        "Şıklar · “→” sütunları o şıkkın hangi sonuca/özelliğe kaç puan verdiği "
        "(boş ya da 0 = puan yok, eksi değer de olur)"
    )

    def _targets(self, question):
        """(field name, label, kind, id) for each weight column of this question's quiz."""
        if question is None:
            return []
        quiz = question.quiz
        if quiz.scoring_strategy == Quiz.ScoringStrategy.OUTCOME_MATCH:
            rows = quiz.outcomes.values_list("id", "title")
            return [(f"{WEIGHT_PREFIX}o{pk}", f"→ {title}", "outcome", pk) for pk, title in rows]
        if quiz.scoring_strategy == TRAIT_PROFILE:
            rows = quiz.traits.values_list("id", "name")
            return [(f"{WEIGHT_PREFIX}t{pk}", f"→ {name}", "trait", pk) for pk, name in rows]
        return []

    def get_fields(self, request, obj=None):
        fields = ["order", "text", "image", "image_alt"]
        if obj is not None and obj.quiz.scoring_strategy == RANGE:
            fields.append("points")
        return fields + [name for name, *_rest in self._targets(obj)]

    def get_formset(self, request, obj=None, **kwargs):
        targets = self._targets(obj)
        attrs = {
            "weight_targets": tuple((name, kind, pk) for name, _label, kind, pk in targets),
            **weight_fields((name, label) for name, label, *_rest in targets),
        }
        kwargs["form"] = type("QuestionOptionForm", (self.form,), attrs)
        return super().get_formset(request, obj, **kwargs)

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("weights")


class QuestionAdminForm(SafeImageModelForm):
    class Meta:
        model = Question
        fields = "__all__"


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    form = QuestionAdminForm
    inlines = [OptionInline]
    list_display = ["text", "quiz", "order", "option_total"]
    list_filter = ["quiz"]
    list_select_related = ["quiz"]
    search_fields = ["text", "quiz__title"]
    autocomplete_fields = ["quiz"]
    fields = ["quiz", "order", "text", ("image", "image_alt")]

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(option_total=Count("options"))

    @admin.display(description=gettext_lazy("seçenek sayısı"), ordering="option_total")
    def option_total(self, obj):
        return obj.option_total

    def get_inlines(self, request, obj):
        return self.inlines if obj is not None else []

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        report_live_edit(request, form.instance.quiz)

    def delete_model(self, request, obj):
        quiz = obj.quiz
        super().delete_model(request, obj)
        report_live_edit(request, quiz)


# --- Attempts (read-only) ----------------------------------------------------------------


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = [
        "public_id",
        "quiz",
        "outcome",
        "fit",
        "quiz_version",
        "created_at",
        "expires_at",
    ]
    list_filter = ["quiz", "fit"]
    list_select_related = ["quiz", "outcome"]
    date_hierarchy = "created_at"
    # client_key and answers_hash are technical/abuse-detection data: not shown.
    fields = [
        "public_id",
        "quiz",
        "quiz_version",
        "outcome",
        "score_data",
        "compared_with",
        "fit",
        "created_at",
        "expires_at",
    ]
    readonly_fields = fields

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
