"""Membership pages. Thin views; logic lives in services.py.

Every page here is personal: never cached, never indexed. Messages are only added
before a redirect to another account page, so they never land on a CDN-cached page.
"""

from functools import wraps

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.utils.translation import gettext as _
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST, require_safe

from apps.core.clients import client_key, hit_rate_limit
from apps.quizzes import play
from apps.seo.meta import build_meta

from . import services
from .forms import (
    DeleteAccountForm,
    EmailChangeForm,
    LoginForm,
    ProfileForm,
    ResendVerificationForm,
    SignupForm,
    StyledPasswordChangeForm,
    StyledPasswordResetForm,
    StyledSetPasswordForm,
)
from .models import Profile

PAGE_SIZE = 12
HOUR = 60 * 60


def _meta(request, title):
    return build_meta(title=title, path=request.path, noindex=True)


def _closed(request):
    return render(
        request,
        "accounts/closed.html",
        {"meta": _meta(request, _("Üyelik"))},
        status=503,
    )


def accounts_open(view):
    """Membership pages answer only once e-mail is configured (ACCOUNTS_ENABLED)."""

    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not settings.ACCOUNTS_ENABLED:
            return _closed(request)
        return view(request, *args, **kwargs)

    return wrapper


def _rate_limited(request, scope: str) -> bool:
    return hit_rate_limit(scope, client_key(request), settings.SIGNUP_RATE_LIMIT, HOUR)


def _profile(user):
    return Profile.objects.filter(user=user).first()


def _login_member(request, user):
    login(request, user, backend="django.contrib.auth.backends.AllowAllUsersModelBackend")
    services.claim_session_attempts(request.session, user)


# --- Sign-up and verification ---------------------------------------------------------


@never_cache
@accounts_open
def signup(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")
    form = SignupForm(request.POST or None)
    if request.method == "POST":
        if _rate_limited(request, "signup"):
            form.add_error(None, _("Çok fazla deneme yapıldı. Bir saat sonra tekrar dene."))
        elif form.is_bot:
            return redirect("accounts:signup_done")
        elif form.is_valid():
            services.register(form)
            return redirect("accounts:signup_done")
    return render(
        request,
        "accounts/signup.html",
        {"form": form, "meta": _meta(request, _("Üye ol"))},
        status=429 if form.non_field_errors() else 200,
    )


@never_cache
@require_safe
@accounts_open
def signup_done(request):
    return render(
        request, "accounts/signup_done.html", {"meta": _meta(request, _("E-postanı kontrol et"))}
    )


@never_cache
@accounts_open
def resend_verification(request):
    form = ResendVerificationForm(request.POST or None)
    if request.method == "POST":
        if _rate_limited(request, "resend"):
            form.add_error(None, _("Çok fazla deneme yapıldı. Bir saat sonra tekrar dene."))
        elif form.is_valid():
            services.resend_verification(form.cleaned_data["email"])
            return redirect("accounts:signup_done")
    return render(
        request,
        "accounts/resend.html",
        {"form": form, "meta": _meta(request, _("Doğrulama bağlantısını yeniden gönder"))},
    )


@never_cache
@accounts_open
def verify(request, uidb64, token):
    """GET shows a button; only the POST activates (mail scanners follow links)."""
    user = services.user_from_link(uidb64, token)
    if user is None:
        return render(
            request,
            "accounts/verify_invalid.html",
            {"meta": _meta(request, _("Bağlantı geçersiz"))},
            status=400,
        )
    if request.method == "POST":
        services.activate(user)
        _login_member(request, user)
        messages.success(request, _("E-postan doğrulandı, hoş geldin!"))
        return redirect("accounts:dashboard")
    return render(request, "accounts/verify.html", {"meta": _meta(request, _("Hesabını doğrula"))})


# --- Log in / out, password -----------------------------------------------------------


@method_decorator(accounts_open, name="dispatch")
@method_decorator(never_cache, name="dispatch")
class LoginView(auth_views.LoginView):
    template_name = "accounts/login.html"
    authentication_form = LoginForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        response = super().form_valid(form)
        services.claim_session_attempts(self.request.session, form.get_user())
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["meta"] = _meta(self.request, _("Giriş yap"))
        return context


@method_decorator(never_cache, name="dispatch")
class LogoutView(auth_views.LogoutView):
    """POST logs out (Django's LogoutView). GET shows a confirm form: the navbar
    lives on CDN-cached pages, so it can only link here, without a CSRF token."""

    http_method_names = ["get", "head", "post", "options"]

    def get(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect(settings.LOGOUT_REDIRECT_URL)
        return render(request, "accounts/logout.html", {"meta": _meta(request, _("Çıkış yap"))})


@method_decorator(accounts_open, name="dispatch")
@method_decorator(never_cache, name="dispatch")
class PasswordResetView(auth_views.PasswordResetView):
    template_name = "accounts/password_reset.html"
    form_class = StyledPasswordResetForm
    email_template_name = "accounts/email/password_reset_body.txt"
    subject_template_name = "accounts/email/password_reset_subject.txt"
    success_url = reverse_lazy("accounts:password_reset_done")
    extra_email_context = {"site_url": settings.SITE_URL.rstrip("/")}

    def form_valid(self, form):
        if _rate_limited(self.request, "reset"):
            form.add_error(None, _("Çok fazla deneme yapıldı. Bir saat sonra tekrar dene."))
            return self.form_invalid(form)
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["meta"] = _meta(self.request, _("Parolamı unuttum"))
        return context


@method_decorator(accounts_open, name="dispatch")
@method_decorator(never_cache, name="dispatch")
class PasswordResetDoneView(auth_views.PasswordResetDoneView):
    template_name = "accounts/password_reset_done.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["meta"] = _meta(self.request, _("E-postanı kontrol et"))
        return context


@method_decorator(accounts_open, name="dispatch")
@method_decorator(never_cache, name="dispatch")
class PasswordResetConfirmView(auth_views.PasswordResetConfirmView):
    template_name = "accounts/password_reset_confirm.html"
    form_class = StyledSetPasswordForm
    success_url = reverse_lazy("accounts:login")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, _("Parolan değişti. Yeni parolanla giriş yapabilirsin."))
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["meta"] = _meta(self.request, _("Yeni parola"))
        return context


@method_decorator(never_cache, name="dispatch")
class PasswordChangeView(auth_views.PasswordChangeView):
    template_name = "accounts/password_change.html"
    form_class = StyledPasswordChangeForm
    success_url = reverse_lazy("accounts:settings")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, _("Parolan değişti."))
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["meta"] = _meta(self.request, _("Parolanı değiştir"))
        return context


# --- Member area ----------------------------------------------------------------------


@never_cache
@require_safe
@login_required
def dashboard(request):
    claimed = request.session.pop(services.CLAIMED_SESSION_KEY, 0)
    return render(
        request,
        "accounts/dashboard.html",
        {
            "profile": _profile(request.user),
            "claimed": claimed,
            "attempts": services.member_attempts(request.user)[:5],
            "favorites": services.favorite_quizzes(request.user)[:3],
            "meta": _meta(request, _("Hesabım")),
        },
    )


@never_cache
@require_safe
@login_required
def history(request):
    page = Paginator(services.member_attempts(request.user), PAGE_SIZE).get_page(
        request.GET.get("sayfa")
    )
    return render(
        request,
        "accounts/history.html",
        {"page_obj": page, "meta": _meta(request, _("Sonuçlarım"))},
    )


@never_cache
@require_POST
@login_required
def delete_result(request, public_id):
    if not services.delete_attempt(request.user, public_id):
        raise Http404
    owned = request.session.get(play.SESSION_KEY, [])
    if str(public_id) in owned:
        request.session[play.SESSION_KEY] = [value for value in owned if value != str(public_id)]
    messages.success(request, _("Sonuç silindi."))
    return redirect("accounts:history")


@never_cache
@require_safe
@login_required
def favorites(request):
    page = Paginator(services.favorite_quizzes(request.user), PAGE_SIZE).get_page(
        request.GET.get("sayfa")
    )
    return render(
        request,
        "accounts/favorites.html",
        {"page_obj": page, "meta": _meta(request, _("Favorilerim"))},
    )


@never_cache
@login_required
def favorite(request, slug):
    """Add/remove one quiz. The quiz page is CDN-cached, so it only links here."""
    quiz = play.published_quiz(slug)
    if quiz is None:
        raise Http404
    if request.method == "POST":
        on = request.POST.get("action") == "add"
        services.set_favorite(request.user, quiz, on)
        if on:
            text = _("“%(title)s” favorilerine eklendi.")
        else:
            text = _("“%(title)s” favorilerinden çıkarıldı.")
        messages.success(request, text % {"title": quiz.title})
        return redirect("accounts:favorite", slug=quiz.slug)
    return render(
        request,
        "accounts/favorite.html",
        {
            "quiz": quiz,
            "is_favorite": services.is_favorite(request.user, quiz),
            "meta": _meta(request, _("Favoriler")),
        },
    )


@never_cache
@login_required
def settings_view(request):
    profile = _profile(request.user)  # None e.g. for a superuser made with createsuperuser
    form = ProfileForm(request.POST or None, instance=profile) if profile else None
    if request.method == "POST":
        if form is None:
            raise Http404
        if form.is_valid():
            form.save()
            messages.success(request, _("Bilgilerin kaydedildi."))
            return redirect("accounts:settings")
    return render(
        request,
        "accounts/settings.html",
        {"form": form, "meta": _meta(request, _("Hesap ayarları"))},
    )


@never_cache
@login_required
def email_change(request):
    if _profile(request.user) is None:  # the new address waits on the profile
        raise Http404
    form = EmailChangeForm(request.user, request.POST or None)
    if request.method == "POST":
        if _rate_limited(request, "email"):
            form.add_error(None, _("Çok fazla deneme yapıldı. Bir saat sonra tekrar dene."))
        elif form.is_valid():
            services.request_email_change(request.user, form.cleaned_data["email"])
            messages.info(
                request,
                _(
                    "Yeni adresine bir onay bağlantısı gönderdik. "
                    "Bağlantıya tıklayana kadar e-postan değişmez."
                ),
            )
            return redirect("accounts:settings")
    return render(
        request,
        "accounts/email_change.html",
        {"form": form, "meta": _meta(request, _("E-postanı değiştir"))},
    )


@never_cache
@login_required
def email_confirm(request, token):
    if request.method == "POST":
        if services.confirm_email_change(request.user, token):
            messages.success(request, _("E-posta adresin güncellendi."))
        else:
            messages.error(request, _("Bu bağlantı geçersiz ya da süresi dolmuş."))
        return redirect("accounts:settings")
    return render(
        request,
        "accounts/email_confirm.html",
        {"meta": _meta(request, _("E-posta değişikliğini onayla"))},
    )


@never_cache
@login_required
def delete_account(request):
    form = DeleteAccountForm(request.user, request.POST or None)
    if request.method == "POST" and not request.user.is_staff and form.is_valid():
        services.delete_account(request.user)
        logout(request)
        return redirect("accounts:deleted")
    return render(
        request,
        "accounts/delete.html",
        {"form": form, "meta": _meta(request, _("Hesabını sil"))},
    )


@never_cache
@require_safe
def deleted(request):
    return render(request, "accounts/deleted.html", {"meta": _meta(request, _("Hesabın silindi"))})
