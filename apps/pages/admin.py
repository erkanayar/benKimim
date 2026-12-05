from django.contrib import admin

from .models import LegalPage


@admin.register(LegalPage)
class LegalPageAdmin(admin.ModelAdmin):
    """The five pages are created by a migration; they can be edited, not added or removed."""

    list_display = ["title", "kind", "last_updated", "updated_at"]
    readonly_fields = ["kind", "updated_at"]
    fields = ["kind", "title", "description", "last_updated", "body", "updated_at"]
    view_on_site = True

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
