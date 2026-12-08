from django.urls import path
from django.views.generic import RedirectView

from . import views

app_name = "accounts"

urlpatterns = [
    path("kayit/", views.signup, name="signup"),
    path("kayit/tamam/", views.signup_done, name="signup_done"),
    path("kayit/yeniden-gonder/", views.resend_verification, name="resend"),
    path("kayit/dogrula/<uidb64>/<token>/", views.verify, name="verify"),
    path("giris/", views.LoginView.as_view(), name="login"),
    path("cikis/", views.LogoutView.as_view(), name="logout"),
    path("parola/sifirla/", views.PasswordResetView.as_view(), name="password_reset"),
    path(
        "parola/sifirla/gonderildi/",
        views.PasswordResetDoneView.as_view(),
        name="password_reset_done",
    ),
    path(
        "parola/sifirla/<uidb64>/<token>/",
        views.PasswordResetConfirmView.as_view(),
        name="password_reset_confirm",
    ),
    # The old "Hesabım" overview was removed; old links land on the results list.
    path("hesap/", RedirectView.as_view(pattern_name="accounts:history")),
    path("hesap/sonuclarim/", views.history, name="history"),
    path("hesap/sonuclarim/<uuid:public_id>/sil/", views.delete_result, name="delete_result"),
    path("hesap/favoriler/", views.favorites, name="favorites"),
    path("hesap/favori/<slug:slug>/", views.favorite, name="favorite"),
    path("hesap/ayarlar/", views.settings_view, name="settings"),
    path("hesap/parola/", views.PasswordChangeView.as_view(), name="password_change"),
    path("hesap/eposta/", views.email_change, name="email_change"),
    path("hesap/eposta/onayla/<str:token>/", views.email_confirm, name="email_confirm"),
    path("hesap/sil/", views.delete_account, name="delete"),
    path("hesap/silindi/", views.deleted, name="deleted"),
]
