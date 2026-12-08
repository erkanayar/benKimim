from django.contrib import admin

from .models import Favorite, Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "display_name", "email_verified_at", "terms_accepted_at")
    list_select_related = ("user",)
    search_fields = ("user__username", "user__email", "display_name")
    readonly_fields = (
        "user",
        "age_confirmed_at",
        "terms_accepted_at",
        "terms_version",
        "email_verified_at",
        "pending_email",
    )

    def has_add_permission(self, request):
        return False  # profiles are created at sign-up


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ("user", "quiz", "created_at")
    list_select_related = ("user", "quiz")
    readonly_fields = ("user", "quiz", "created_at")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
