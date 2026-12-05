from django.contrib import admin
from django.db.models import Count
from django.utils.translation import gettext_lazy as _

from .models import Category, QuizSlugHistory


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "color", "sort_order", "is_active", "quiz_total"]
    list_editable = ["sort_order", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["name", "slug"]
    prepopulated_fields = {"slug": ["name"]}

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(quiz_total=Count("quizzes"))

    @admin.display(description=_("test sayısı"), ordering="quiz_total")
    def quiz_total(self, obj):
        return obj.quiz_total


@admin.register(QuizSlugHistory)
class QuizSlugHistoryAdmin(admin.ModelAdmin):
    """Filled automatically when a quiz slug changes; delete a row to stop that redirect."""

    list_display = ["old_slug", "quiz", "created_at"]
    search_fields = ["old_slug", "quiz__title"]
    list_select_related = ["quiz"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
