from django.urls import path

from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.home, name="home"),
    path("testler/", views.quiz_list, name="quiz_list"),
    path("kategori/<slug:slug>/", views.category_detail, name="category"),
    path("ara/", views.search, name="search"),
    path("test/<slug:slug>/", views.quiz_detail, name="quiz_detail"),
]
