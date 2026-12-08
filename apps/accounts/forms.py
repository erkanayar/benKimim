from django import forms
from django.contrib.auth import get_user_model, password_validation
from django.contrib.auth.forms import (
    AuthenticationForm,
    PasswordChangeForm,
    PasswordResetForm,
    SetPasswordForm,
    UserCreationForm,
)
from django.utils.translation import gettext_lazy as _

from .models import Profile

User = get_user_model()

USERNAME_MAX_LENGTH = 30


class StyledFormMixin:
    """Adds the design-system classes to every widget (templates stay generic)."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget = field.widget
            css = "form-check" if isinstance(widget, forms.CheckboxInput) else "form-input"
            widget.attrs["class"] = f"{widget.attrs.get('class', '')} {css}".strip()
        # Django's password help is an HTML list; templates escape everything, so use text.
        for name in ("password1", "new_password1"):
            if name in self.fields:
                self.fields[name].help_text = " ".join(
                    password_validation.password_validators_help_texts()
                )


def normalize_email(value: str) -> str:
    return User.objects.normalize_email(value.strip()).lower()


class SignupForm(StyledFormMixin, UserCreationForm):
    email = forms.EmailField(
        label=_("E-posta"), max_length=254, widget=forms.EmailInput(attrs={"autocomplete": "email"})
    )
    # The Terms carry the 13+ rule (K12), so accepting them is the age statement too:
    # Profile.age_confirmed_at and terms_accepted_at are both set from this one box.
    # The template renders the label with a link.
    terms_accepted = forms.BooleanField(label=_("Kullanım Koşulları'nı okudum ve kabul ediyorum."))
    # Honeypot: hidden from people with CSS; bots tend to fill every field.
    website = forms.CharField(required=False, label=_("Web sitesi"))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        username = self.fields["username"]
        username.max_length = USERNAME_MAX_LENGTH
        username.widget.attrs["maxlength"] = USERNAME_MAX_LENGTH
        username.help_text = _("En fazla 30 karakter: harf, rakam ve @ . + - _")
        self.fields["website"].widget.attrs.update({"tabindex": "-1", "autocomplete": "off"})
        # UserCreationForm offers "password-based authentication: enabled/disabled".
        self.fields.pop("usable_password", None)

    def clean_email(self):
        return normalize_email(self.cleaned_data["email"])

    @property
    def is_bot(self) -> bool:
        return bool(self.data.get("website"))


class ResendVerificationForm(StyledFormMixin, forms.Form):
    email = forms.EmailField(
        label=_("E-posta"), widget=forms.EmailInput(attrs={"autocomplete": "email"})
    )

    def clean_email(self):
        return normalize_email(self.cleaned_data["email"])


class LoginForm(StyledFormMixin, AuthenticationForm):
    """Username or e-mail; an unverified account gets its own message."""

    error_messages = {
        **AuthenticationForm.error_messages,
        "invalid_login": _(
            "Kullanıcı adı/e-posta veya parola hatalı. Parolalar büyük/küçük harfe duyarlıdır."
        ),
        "inactive": _("Hesabın henüz doğrulanmadı. E-postandaki doğrulama bağlantısına tıkla."),
    }

    def __init__(self, request=None, *args, **kwargs):
        super().__init__(request, *args, **kwargs)
        self.fields["username"].label = _("Kullanıcı adı veya e-posta")
        self.fields["username"].max_length = 254
        self.fields["username"].widget.attrs["maxlength"] = 254

    def clean_username(self):
        value = self.cleaned_data["username"].strip()
        if "@" in value:
            user = User.objects.filter(email__iexact=value).only("username").first()
            if user is not None:
                return user.get_username()
        return value


class StyledPasswordResetForm(StyledFormMixin, PasswordResetForm):
    pass


class StyledSetPasswordForm(StyledFormMixin, SetPasswordForm):
    pass


class StyledPasswordChangeForm(StyledFormMixin, PasswordChangeForm):
    pass


class ProfileForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("display_name",)
        help_texts = {
            "display_name": _("Hesap sayfanda seni böyle selamlarız. Boş bırakabilirsin.")
        }


class EmailChangeForm(StyledFormMixin, forms.Form):
    email = forms.EmailField(
        label=_("Yeni e-posta"), widget=forms.EmailInput(attrs={"autocomplete": "email"})
    )
    password = forms.CharField(
        label=_("Parolan"),
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "current-password"}),
    )

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_email(self):
        email = normalize_email(self.cleaned_data["email"])
        if email == self.user.email.lower():
            raise forms.ValidationError(_("Bu zaten şu anki e-posta adresin."))
        return email

    def clean_password(self):
        password = self.cleaned_data["password"]
        if not self.user.check_password(password):
            raise forms.ValidationError(_("Parola hatalı."))
        return password


class DeleteAccountForm(StyledFormMixin, forms.Form):
    password = forms.CharField(
        label=_("Parolan"),
        strip=False,
        widget=forms.PasswordInput(attrs={"autocomplete": "current-password"}),
    )
    confirm = forms.BooleanField(
        label=_("Hesabımın ve tüm verilerimin kalıcı olarak silineceğini anlıyorum.")
    )

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_password(self):
        password = self.cleaned_data["password"]
        if not self.user.check_password(password):
            raise forms.ValidationError(_("Parola hatalı."))
        return password
