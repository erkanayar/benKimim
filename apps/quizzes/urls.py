from django.urls import path

from . import views

app_name = "quizzes"

urlpatterns = [
    path("test/<slug:slug>/coz/", views.play_quiz, name="play"),
    path("test/<slug:slug>/tamamla/", views.complete_quiz, name="complete"),
    path("test/<slug:slug>/sonuc/<slug:outcome_slug>/", views.outcome, name="outcome"),
    path("sonuc/<uuid:public_id>/", views.result, name="result"),
    path("sonuc/<uuid:public_id>/geri-bildirim/", views.result_feedback, name="feedback"),
    path("karsilastir/<slug:code>/", views.compare_invite, name="compare"),
]
