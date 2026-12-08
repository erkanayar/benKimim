"""Single-use e-mail links: account verification and e-mail change."""

from django.conf import settings
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.core import signing
from django.utils.crypto import salted_hmac


class EmailVerificationTokenGenerator(PasswordResetTokenGenerator):
    """Like the password reset token, but void once the account is active."""

    key_salt = "apps.accounts.tokens.EmailVerificationTokenGenerator"

    def _make_hash_value(self, user, timestamp):
        return f"{user.pk}{user.email}{user.is_active}{timestamp}"


verification_token = EmailVerificationTokenGenerator()

EMAIL_CHANGE_SALT = "apps.accounts.email-change"


def email_change_digest(user_pk: int, old: str, new: str) -> str:
    """Keyed hash of both addresses. The link carries only this, never an address (a signed
    value is readable by anyone; URLs end up in logs and browser history). It also voids the
    link once the change is done (old address differs) or a newer request replaced it."""
    return salted_hmac(EMAIL_CHANGE_SALT, f"{user_pk}|{old}|{new}").hexdigest()[:32]


def email_change_token(user, new_email: str) -> str:
    digest = email_change_digest(user.pk, user.email, new_email)
    return signing.dumps({"u": user.pk, "d": digest}, salt=EMAIL_CHANGE_SALT)


def read_email_change_token(token: str) -> dict | None:
    try:
        data = signing.loads(token, salt=EMAIL_CHANGE_SALT, max_age=settings.PASSWORD_RESET_TIMEOUT)
    except signing.BadSignature:  # also covers SignatureExpired
        return None
    if not isinstance(data, dict) or not {"u", "d"} <= data.keys():
        return None  # e.g. a link in the old format (with addresses) sent before 2026-12-08
    return data
