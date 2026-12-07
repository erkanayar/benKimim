from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path("", include("apps.seo.urls")),
    path("", include("apps.pages.urls")),
    path("", include("apps.catalog.urls")),
    path("", include("apps.quizzes.urls")),
    path("", include("apps.ai.urls")),
    path("", include("apps.accounts.urls")),
    path("", include("apps.core.urls")),
]

if settings.DEBUG:  # local media only; production media is served by Supabase Storage
    from django.conf.urls.static import static

    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
