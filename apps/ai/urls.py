from django.urls import path

from . import views

app_name = "ai"

urlpatterns = [
    path("api/sonuc/<uuid:public_id>/ai/", views.personalize, name="personalize"),
]
