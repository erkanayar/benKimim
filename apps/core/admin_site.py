"""Admin site with mandatory two-factor login (TOTP via django-otp; docs/SECURITY_PRIVACY.md §11).

Staff sign in with username, password and a 6-digit authenticator code in one step. A user
without a confirmed device cannot get in; bootstrap the first device with a one-time backup
code (``manage.py addstatictoken <username>``), see docs/DEPLOYMENT.md.
"""

from django.conf import settings
from django.contrib.admin import AdminSite
from django.utils.translation import gettext_lazy as _
from django.utils.translation import ngettext_lazy
from django_otp.admin import OTPAdminAuthenticationForm, OTPAdminSite
from django_otp.plugins.otp_static.models import StaticDevice
from django_otp.plugins.otp_totp.models import TOTPDevice


class AdminOTPLoginForm(OTPAdminAuthenticationForm):
    """Single-step login: username, password and code together.

    django-otp asks the user to pick a device first. Here the device follows from the
    code itself: digits → the authenticator app (TOTP), anything else → a backup code.
    Only that one device is tried, so a typo never throttles the other one.
    """

    otp_error_messages = {
        **OTPAdminAuthenticationForm.otp_error_messages,
        "token_required": _("Doğrulama uygulamandaki 6 haneli kodu gir."),
        "invalid_token": _(
            "Kod geçersiz ya da süresi dolmuş. Uygulamadaki güncel kodu gir ve tekrar dene."
        ),
        "n_failed_attempts": ngettext_lazy(
            "Çok fazla hatalı deneme. %(failure_count)d hatalı denemeden sonra "
            "bir süre beklemen gerekiyor.",
            "Çok fazla hatalı deneme. %(failure_count)d hatalı denemeden sonra "
            "bir süre beklemen gerekiyor.",
            "failure_count",
        ),
        "verification_not_allowed": _("Bu cihazla doğrulama şu an mümkün değil."),
        "device_required": _(
            "Bu hesap için uygun bir doğrulama cihazı yok ya da kod biçimi hatalı."
        ),
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["otp_token"].label = _("Doğrulama kodu")
        self.fields["otp_token"].widget.attrs.update(
            {"autocomplete": "one-time-code", "maxlength": "16"}
        )

    def _chosen_device(self, user):
        device = super()._chosen_device(user)
        token = (self.cleaned_data.get("otp_token") or "").strip()
        if device is None and token:
            model = TOTPDevice if token.isdigit() else StaticDevice
            device = model.objects.filter(user=user, confirmed=True).first()
        return device

    def _update_form(self, user):
        """django-otp re-renders the password into the page after a failed code; we don't."""


# Admin sections in order of daily use; anything not listed follows alphabetically.
APP_ORDER = ["catalog", "quizzes", "ai", "pages", "accounts", "auth"]


class BenkimimAdminSite(OTPAdminSite):
    """``admin.site``; the 2FA login is used only while ``ADMIN_OTP_REQUIRED`` is on."""

    site_header = _("benkimim? yönetim")
    site_title = _("benkimim? yönetim")
    index_title = _("Genel bakış")

    def __init__(self, name="admin"):
        super().__init__(name)

    def get_app_list(self, request, app_label=None):
        apps = super().get_app_list(request, app_label)
        rank = {label: i for i, label in enumerate(APP_ORDER)}
        return sorted(apps, key=lambda app: rank.get(app["app_label"], len(APP_ORDER)))

    def index(self, request, extra_context=None):
        """Home page with live figures above the usual model list (admin/index.html)."""
        from . import admin_dashboard  # imports models of other apps; load lazily

        context = {"dashboard": admin_dashboard.build(), **(extra_context or {})}
        return super().index(request, extra_context=context)

    @property
    def login_form(self):
        return AdminOTPLoginForm if settings.ADMIN_OTP_REQUIRED else None

    @property
    def login_template(self):
        return "admin/otp_login.html" if settings.ADMIN_OTP_REQUIRED else None

    def has_permission(self, request):
        if not settings.ADMIN_OTP_REQUIRED:
            return AdminSite.has_permission(self, request)
        return super().has_permission(request)
