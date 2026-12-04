from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("internal/cron/cleanup/", views.cron_cleanup, name="cron_cleanup"),
]
